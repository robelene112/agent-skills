#!/usr/bin/env python3
"""Read classic Outlook mail and export selected attachments on demand."""

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import queue
import shutil
import subprocess
import sys
import threading
import time
from collections import deque


ATTACHMENT_ACTIONS = ('list-attachments', 'save-attachment')


def stage_windows_script(powershell, source, digest):
    """Install the WSL source as a Windows-local helper, keeping file metadata."""
    request = base64.b64encode(json.dumps({'source': source, 'sha256': digest}).encode()).decode('ascii')
    # Only installer operations run as commands. The mail helper itself always
    # runs with -File, under the user's existing execution policy.
    command = r'''
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
try {
    $request = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('__REQUEST__')) | ConvertFrom-Json
    $local = [Environment]::GetFolderPath('LocalApplicationData')
    if ($local -notmatch '^[A-Za-z]:\\') { throw 'LocalApplicationData must be on a local Windows drive.' }
    if ((Get-FileHash -LiteralPath $request.source -Algorithm SHA256).Hash -ne $request.sha256) {
        throw 'The source helper changed during installation. Run the wrapper again.'
    }
    $root = Join-Path $local ('agent-skills\outlook-local\' + $request.sha256)
    [void][IO.Directory]::CreateDirectory($root)
    $target = Join-Path $root 'outlook-local.ps1'
    if (-not [IO.File]::Exists($target)) {
        $temporary = Join-Path $root ([Guid]::NewGuid().ToString() + '.ps1')
        try {
            # Windows file copy retains alternate streams, including an existing
            # Zone.Identifier. Do not strip download markers or unblock files.
            [IO.File]::Copy($request.source, $temporary, $false)
            if ((Get-FileHash -LiteralPath $temporary -Algorithm SHA256).Hash -ne $request.sha256) {
                throw 'The copied helper does not match its source.'
            }
            try { [IO.File]::Move($temporary, $target) }
            catch { if (-not [IO.File]::Exists($target)) { throw } }
        } finally {
            if ([IO.File]::Exists($temporary)) { [IO.File]::Delete($temporary) }
        }
    }
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash -ne $request.sha256) {
        throw 'The installed helper was modified. Inspect the local application cache.'
    }
    @{ok = $true; script = $target} | ConvertTo-Json -Compress
} catch {
    @{ok = $false; error = $_.Exception.Message} | ConvertTo-Json -Compress
    exit 2
}
'''.replace('__REQUEST__', request)
    result = subprocess.run(
        [powershell, '-NoLogo', '-NoProfile', '-NonInteractive', '-Command', command],
        capture_output=True, timeout=15,
    )
    try:
        data = json.loads(result.stdout.decode('utf-8-sig'))
        if result.returncode or data.get('ok') is not True:
            raise RuntimeError(data.get('error', 'Windows helper installation failed.'))
        target = data['script']
        if not isinstance(target, str) or len(target) < 4 or target[1:3] != ':\\':
            raise ValueError('Expected a local Windows helper path')
        return target
    except (ValueError, KeyError, TypeError, AttributeError, UnicodeError) as exc:
        detail = result.stderr.decode('utf-8-sig', errors='replace').strip()
        raise RuntimeError('Windows helper installation did not return a valid local path. ' + detail) from exc


def invocation(action, options):
    script = Path(__file__).resolve().with_suffix('.ps1')
    powershell = shutil.which('powershell.exe')
    if os.name == 'nt':
        windows_script = str(script)
    else:
        if 'microsoft' not in Path('/proc/sys/kernel/osrelease').read_text().lower():
            raise RuntimeError('Run this helper on Windows or its WSL environment, not the VPS.')
        powershell = powershell or '/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
        windows_script = subprocess.run(
            ['wslpath', '-w', str(script)], check=True, capture_output=True, text=True, timeout=5,
        ).stdout.strip()
    if not powershell or not Path(powershell).is_file():
        raise RuntimeError('Windows PowerShell was not found in this environment.')
    if os.name != 'nt':
        windows_script = stage_windows_script(powershell, windows_script, hashlib.sha256(script.read_bytes()).hexdigest())
    encoded = base64.b64encode(json.dumps(options, ensure_ascii=True).encode('utf-8')).decode('ascii')
    return [powershell, '-NoLogo', '-NoProfile', '-NonInteractive', '-File', windows_script,
            '-Action', action, '-QueryBase64', encoded]


def prepare_attachment_output(options):
    """Keep downloads in the selected workspace, even when run inside a checkout."""
    directory = options.get('output_dir')
    expected = 'Use ~/projects/<project>/bijlagen as output_dir for an existing project.'
    if not isinstance(directory, str) or not directory.strip():
        raise ValueError(expected)
    target = Path(directory).expanduser()
    if target.name != 'bijlagen' or '..' in target.parts:
        raise ValueError(expected)
    projects = (Path.home() / 'projects').resolve(strict=True)
    project = target.parent.resolve(strict=True)
    if project.parent != projects or not project.is_dir():
        raise ValueError(expected)
    local = project / 'bijlagen'
    if local.is_symlink() or local.resolve() != local:
        raise ValueError('The bijlagen folder must be a real project directory, not a link.')
    for folder in (local, *local.parents):
        marker = folder / '.git'
        if marker.exists() or marker.is_symlink() or folder.name.lower() == '.git':
            raise ValueError('Keep bijlagen outside Git repositories and worktrees.')
    local.mkdir(mode=0o700, exist_ok=True)
    windows_path = str(local)
    if os.name != 'nt':
        windows_path = subprocess.run(
            ['wslpath', '-w', windows_path], check=True, capture_output=True, text=True, timeout=5,
        ).stdout.rstrip('\r\n')
    options['output_dir'] = windows_path
    return local


def use_local_attachment_path(data, directory):
    if directory is not None and data['ok']:
        attachment = data.get('attachment')
        name = attachment.get('saved_name') if isinstance(attachment, dict) else None
        if not isinstance(name, str) or name in ('', '.', '..') or Path(name).name != name:
            raise RuntimeError('Outlook did not return a valid saved attachment name.')
        attachment['path'] = str(directory / name)


def benchmark_search(request, options, timeout, startup_ms):
    """Report search counters only, first cold and then in the same session."""
    previous = None
    for attempt in (1, 2):
        start = time.monotonic()
        query = dict(options, stream=True, budget_seconds=min(120, max(1, timeout - 5)))
        refs = set()
        metrics = {'pass': attempt, 'startup_ms': startup_ms, 'first_hit_ms': None,
                   'body_reads': 0, 'contact_index_skips': 0, 'unread_restorations': 0}
        while True:
            data = request({'action': 'search', 'options': query}, timeout)
            if not data['ok']:
                print(json.dumps({'pass': attempt, 'complete': False, 'error': 'search_failed',
                                  'unread_state_verified': False}), flush=True)
                return 2
            elapsed = round((time.monotonic() - start) * 1000)
            refs.update(msg['ref'] for msg in data['messages'])
            if refs and metrics['first_hit_ms'] is None:
                metrics['first_hit_ms'] = elapsed
            for key in ('body_reads', 'contact_index_skips', 'unread_restorations'):
                metrics[key] += data.get(key, 0)
            token = data['continuation']
            metrics.update(elapsed_ms=elapsed, matches=len(refs), phase=data.get('phase'),
                           candidates=data.get('candidates_checked_total', 0),
                           fallbacks=len(data['engine']['fallbacks']),
                           issues=sorted({issue['code'] for issue in data['issues']}),
                           complete=not token and data['search_complete_in_outlook_data'] and not data['issues'])
            if not token and previous is not None:
                metrics['same_matches'] = refs == previous
            print(json.dumps(metrics), flush=True)
            if not token:
                if not metrics['complete'] or (previous is not None and refs != previous):
                    return 2
                previous = refs
                break
            query = {'continuation': token, 'budget_seconds': query['budget_seconds']}
    return 0


def session(timeout, benchmark=None):
    """Relay JSON lines to one foreground helper with an in-memory mail cache."""
    started = time.monotonic()
    process = subprocess.Popen(invocation('session', {}), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, text=True, encoding='utf-8', bufsize=1)
    lines = queue.Queue()
    errors = deque(maxlen=16)

    def read_output():
        try:
            for line in process.stdout:
                lines.put(line)
        finally:
            lines.put(None)

    def read_errors():
        for line in process.stderr:
            errors.append(line[-1000:])

    readers = [threading.Thread(target=read_output, daemon=True), threading.Thread(target=read_errors, daemon=True)]
    for reader in readers:
        reader.start()

    def receive(seconds):
        try:
            line = lines.get(timeout=seconds)
        except queue.Empty:
            raise subprocess.TimeoutExpired('Outlook session helper', seconds) from None
        if line is None:
            readers[1].join(timeout=1)
            raise RuntimeError('Outlook session ended without JSON. ' + ''.join(errors).strip())
        data = json.loads(line.lstrip('\ufeff'))
        if not isinstance(data, dict) or not isinstance(data.get('ok'), bool):
            raise RuntimeError('Outlook session returned an invalid response.')
        return data

    def exchange(request, seconds):
        # Escaped JSON keeps Unicode data intact across console code pages.
        process.stdin.write(json.dumps(request, ensure_ascii=True) + '\n')
        process.stdin.flush()
        return receive(seconds)

    try:
        ready = receive(timeout)
        if not ready.get('ok'):
            print(json.dumps(ready, ensure_ascii=False), flush=True)
            return 2
        if ready.get('ready') is not True:
            raise RuntimeError('Outlook helper did not confirm session startup.')
        ready['startup_ms'] = round((time.monotonic() - started) * 1000, 1)
        if benchmark is not None:
            return benchmark_search(exchange, benchmark, timeout, ready['startup_ms'])
        print(json.dumps(ready, ensure_ascii=False), flush=True)
        for line in sys.stdin:
            try:
                request = json.loads(line)
                if not isinstance(request, dict) or request.get('action') not in ('probe', 'search', 'read', *ATTACHMENT_ACTIONS, 'refresh', 'close'):
                    raise ValueError('Expected action probe, search, read, list-attachments, save-attachment, refresh or close.')
                if set(request) - {'action', 'options', 'timeout'}:
                    raise ValueError('Unexpected request fields.')
                seconds = request.pop('timeout', timeout)
                if isinstance(seconds, bool) or not isinstance(seconds, int) or not 5 <= seconds <= 180:
                    raise ValueError('timeout must be an integer between 5 and 180.')
                options = request.setdefault('options', {})
                if not isinstance(options, dict):
                    raise ValueError('options must be an object.')
                options['budget_seconds'] = min(120, max(1, seconds - 5))
                directory = prepare_attachment_output(options) if request['action'] == 'save-attachment' else None
            except (ValueError, TypeError, OSError, RuntimeError, subprocess.SubprocessError) as exc:
                print(json.dumps({'ok': False, 'error': str(exc)}), flush=True)
                continue
            data = exchange(request, seconds)
            use_local_attachment_path(data, directory)
            print(json.dumps(data, ensure_ascii=False), flush=True)
            if not data['ok'] or request['action'] == 'close':
                return 0 if data['ok'] else 2
        return 0
    finally:
        # Kill only this helper, never the user's Outlook. EOF/close occurs
        # between requests; a hard timeout still leaves unread state unverified.
        if process.poll() is None:
            process.stdin.close()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        for reader in readers:
            reader.join(timeout=1)
        for stream in (process.stdin, process.stdout, process.stderr):
            stream.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    for action in ('probe', 'search', 'read', *ATTACHMENT_ACTIONS, 'session', 'benchmark'):
        command = commands.add_parser(action)
        command.add_argument('--timeout', type=int, default=40, help='Client timeout in seconds (5-180).')
        if action in ('probe', 'search'):
            command.add_argument('--max-folders', type=int, default=2000)
        if action in ('search', 'benchmark'):
            command.add_argument('--term', dest='terms', action='append', help='Repeat for an OR-union of subject/body terms and contacts.')
            command.add_argument('--contact', dest='contacts', action='append', help='Repeat for contact names/addresses in the same union.')
        if action == 'search':
            command.add_argument('--engine', choices=('table', 'scan'), default='table', help='scan is the reference route for comparison.')
            command.add_argument('--unread-only', action='store_true')
            for flag in ('subject', 'sender', 'participant', 'body', 'received-after', 'received-before', 'store-id', 'folder-contains'):
                command.add_argument('--' + flag)
            command.add_argument('--max-candidates', type=int, default=2000)
            command.add_argument('--limit', type=int, default=50)
            command.add_argument('--offset', type=int, default=0)
        if action in ('read', *ATTACHMENT_ACTIONS):
            command.add_argument('--entry-id', required=True)
            command.add_argument('--store-id', required=True)
        if action == 'read':
            command.add_argument('--body-chars', type=int, default=8000, help='0 returns the full body.')
            command.add_argument('--html', action='store_true')
        if action == 'save-attachment':
            command.add_argument('--index', type=int, required=True, help='One-based index from list-attachments.')
            command.add_argument('--output-dir', required=True, help='~/projects/<project>/bijlagen (created if missing).')
    args = vars(parser.parse_args())
    action, timeout = args.pop('action'), args.pop('timeout')
    if not 5 <= timeout <= 180:
        parser.error('--timeout must be between 5 and 180')
    options = {key: value for key, value in args.items() if value is not None}
    options['budget_seconds'] = min(120, max(1, timeout - 5))
    try:
        if action == 'benchmark':
            if not (options.get('terms') or options.get('contacts')):
                parser.error('benchmark requires --term or --contact')
            return session(timeout, options)
        if action == 'session':
            return session(timeout)
        directory = prepare_attachment_output(options) if action == 'save-attachment' else None
        result = subprocess.run(invocation(action, options), capture_output=True, timeout=timeout)
        try:
            output = result.stdout.decode('utf-8-sig').strip()
            data = json.loads(output)
            if not isinstance(data, dict) or not isinstance(data.get('ok'), bool):
                raise ValueError('Expected an object with a boolean ok field')
        except (ValueError, UnicodeError):
            detail = result.stderr.decode('utf-8-sig', errors='replace').strip()
            raise RuntimeError('PowerShell did not return JSON. Check script execution policy and the active Outlook session. ' + detail)
        use_local_attachment_path(data, directory)
        print(json.dumps(data, ensure_ascii=False))
        return result.returncode or (0 if data.get('ok') else 2)
    except subprocess.TimeoutExpired:
        error = 'Outlook helper timed out. The operation is incomplete and final unread state was not verified. Do not terminate Outlook.'
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        error = str(exc)
    print(json.dumps({'ok': False, 'error': error, 'unread_state_verified': False}, ensure_ascii=False))
    return 2


if __name__ == '__main__':
    sys.exit(main())
