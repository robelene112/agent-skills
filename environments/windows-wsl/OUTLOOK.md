# Local Outlook in Windows/WSL

This environment-specific skill uses an existing classic Outlook session on the
Windows host. The public repository holds generic instructions, helpers and
synthetic tests. The host, Windows user, profile, stores and mail identifiers are
discovered at runtime. Do not put actual mail or account configuration here.

On 2026-10-19 the user confirmed the installed helper's probe, a date-bounded
unread search, and a full-body read of an existing unread message. The message
remained unread without a repair, and no issues were reported. See
[usage and evidence](../../skills/outlook-local/references/usage.md).

## Activate on the laptop

Run the shared setup/update script inside WSL. It recognizes WSL and installs
the Outlook skill alongside the shared personal and Matt Pocock skills:

```bash
curl -fsSL https://raw.githubusercontent.com/robelene112/agent-skills/main/setup.py | python3 -
```

With classic Outlook open, test the local connection separately:

```bash
python3 ~/.agents/skills/outlook-local/scripts/outlook-local.py probe
```

The installer preserves existing configuration and stops on skill conflicts.
It also configures Claude Code when `~/.claude/` already exists or `--claude`
is supplied. Start a new agent session to load the global instructions. The
setup adds a Windows/WSL startup instruction that loads the Outlook skill on
the first request without `direct:` in each session. Setup itself does not start
Outlook or read mail.

## Proactive use during sessions

During active agent sessions, proactively read new mail and surface relevant
actions, deadlines or urgency. Before project work, gather virtually all relevant
mail about the project and contact persons, including read and sent messages and
older correspondence. Use the [context workflow](../../skills/outlook-local/references/proactive-context.md)
for search coverage, reuse and the local check cursor. Recipients as well as
senders can be searched with `--participant`, so sent mail is included.
For project work, prefer one foreground helper `session` with bundled `terms`
and `contacts` and enable `stream: true`. Read relevant message refs on every
page while following the continuation token. The helper reuses folder discovery,
a versioned contact index and message text in memory. Finish
continuations before refreshing at a later check, and close the helper when
mail work ends. The usage reference includes an optional speed test and comparison with the
reference scanner; the new native-filter performance is not yet live-measured.

This permission covers reading, exporting needed attachments through the helper,
and the existing unread repair. There is no periodic work outside an active
agent session. The general recent-mail cursor does not impose a recent-date
cutoff on project context.

Keep this Windows/WSL capability off the VPS skill installation. The VPS can
maintain its source, but cannot use the local Windows Outlook session through
this helper. There is no remote bridge, scheduled export or daemon.

Defaults are all attached mailboxes and accessible mail folders, including
Deleted Items and Junk. The helper reads mail, searches and exports selected
attachments. Its only mailbox write is restoring the unread flag when needed.
Do not assume an online profile is a fully synchronized historical mailbox.

## Block programmatic sending

The helper exposes mailbox discovery, search, reading and attachment export. A Windows
process running as David can still automate Outlook outside the helper if
Windows and Outlook permit it. Use Outlook's own policy to block that path.
Apply it through the authorized Windows or Microsoft 365 administrator on
the work laptop. The shared skills installer does not change Windows policy.

In the [Microsoft Office administrative templates](https://www.microsoft.com/en-us/download/details.aspx?id=49030),
configure these policies under **User Configuration > Administrative Templates
> Microsoft Outlook 2016 > Security > Security Form Settings** for classic
Outlook, including the Microsoft 365 classic client:

1. **Outlook Security Mode**: select **Use Outlook Security Group Policy**.
2. Under **Programmatic Security**, enable **Configure Outlook object model
   prompt when sending mail** and select **Automatically Deny**.

The send setting applies to programmatic sends through the Outlook Object
Model, the route used by an external Outlook script. Outlook's manual Send
button remains available. Check that the existing search and read commands
still work after the policy has taken effect. Other Object Model Guard settings
for address and mailbox access are separate. See [Microsoft's Object Model
Guard documentation](https://learn.microsoft.com/en-us/office/vba/outlook/how-to/security/security-behavior-of-the-outlook-object-model)
and [the Outlook 16 policy definitions](https://getrff.com/admx/outlk16/L_OOMSend/).

Run the bundled `probe` on Windows/WSL after the administrator has applied
the policy and Outlook has reloaded it. In `programmatic_send_policy`,
`deny_policy_present` means the current user's Office policy reads
`AdminSecurityMode = 3` and `PromptOOMSend = 0`. Treat that as configuration
evidence. The probe does not test a send or verify runtime enforcement.
`deny_policy_not_found` means this pair was not found.
`not_verified` means the helper could not check it. For an end-to-end policy
test, use a test profile or mailbox with delivery isolated by the administrator.

This Outlook policy covers the Object Model route. If a mail connector is
available to agents, limit it to reading at the permission source. For Microsoft
Graph, use [mail read permissions and omit send permissions](https://learn.microsoft.com/en-us/graph/permissions-reference#mailread).
Keep agents out of interactive Outlook and webmail sessions that can send.
An environment that exposes only a mailbox reader and isolates the user's
interactive Windows and mail credentials provides a stronger boundary.
