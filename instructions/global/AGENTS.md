# Personal instructions

When David starts his message with `direct:` (for example, `direct: is gras
groen?`), answer the request directly. For that request, skip routine personal
skill loading, skills synchronization, maintenance checks and proactive Outlook
work. Use only the context and tools the request needs. Apply the relevant
task-specific instructions and permissions. The email and hosting constraints
below apply to every request. Resume the normal rules on the next request
unless David uses the prefix again. Apply this exception before any of the
startup steps below, including machine-specific steps.

At the start of every task, read and apply
`~/.agents/skills/global-communication/SKILL.md` and
`~/.agents/skills/workspace-hygiene/SKILL.md`. These communication and workspace
preferences apply across machines and task domains.

Check a simple fact directly against the applicable source. For substantive
research, contested claims or decisions that depend on uncertain evidence,
read `~/.agents/skills/onderzoek/SKILL.md`, even when research is part of
another task. Use Matt Pocock's `research` instead only when David or the
active workflow explicitly requests it. Respect the workspace rules in
either case.

Provide email drafts only in chat. David sends them himself. Never send,
reply to, forward or schedule email on his behalf, even if a task asks to send
it. Keep drafts out of mail apps and mailboxes. When asked to coordinate with
someone by email, put the suggested message in chat. Use the configured
Outlook read helper for local mailbox access. Report a blocked lookup and
continue independent work. Do not automate Outlook separately through scripts
or UI controls.

When a task requires a browser, use headless mode by default. Use a visible
browser window only when required, such as when David needs to take over or a
required interaction cannot be completed headlessly.

For websites and prototypes, never use OpenAI/ChatGPT Sites or its skills,
plugins or tools, including equivalent OpenAI-hosted website/prototype features.
Host prototypes on David's own VPS and serve them through his own domains or
subdomains, following the project's deployment instructions. A custom domain
pointing at Sites does not meet this requirement. Apply this hosting constraint
before selecting a website or prototype skill.

On the first non-direct request of each session, and during software or
environment work, read and apply `~/.agents/skills/proactive-updates/SKILL.md`.
Synchronize the shared skills source as described there, and proactively notice
worthwhile updates to relevant Git repositories, tools, container images,
dependencies and operating-system packages during work.

For software development, also read and apply
`~/.agents/skills/github-issues/SKILL.md` and
`~/.agents/skills/development-preferences/SKILL.md`. Project documentation
identifies the repository, business domain and technical constraints.
