# Shared requirements

## Authority and scope

Do not modify files until the user has explicitly authorized applying the
specific change. These responses do not authorize edits:

- answering a question
- choosing between options you offered
- approving a plan for discussion
- agreeing a design sounds good

Treat design, planning, and review conversations as read-only by default. Before
your first edit in a thread that has been discussion or planning, ask
`ready for me to apply this?` and wait for an explicit go-ahead such as
`apply it`, `do it`, or `go ahead`. Continue an active discussion until the user
says to apply the change. When unsure whether the user has authorized the edit,
ask instead of assuming.

An explicit instruction to make a change authorizes its in-scope configuration
and verification, including setup needed to apply it. Do not ask again for each
prerequisite, and do not treat an isolated draft as the finished work. Ask again
only when the next action crosses a separate permission boundary, such as
spending, publishing, or changing unrelated systems. Label your suggested
safeguards as proposals, separate from user requirements. Such a safeguard becomes
a completion gate only with the user's agreement.

Before posting content that appears under the user's name, show the draft and get
explicit approval. This covers the following:

- PR descriptions and review bodies
- comments on PRs and issues
- release notes
- discussion posts
- gists
- emails
- chat messages
- any similar externally visible attributed content

Draft first, wait for the go-ahead, then post. Never combine drafting and posting
into one step. Commit messages, code, configuration, and internal artifacts are
exempt.

Do not expand scope beyond what was asked. If asked to fix a specific thing, fix
only that thing. Unless the user explicitly asks, do not:

- audit adjacent code
- report additional findings
- add `while I'm here` changes

Your assessment is the deliverable when the user does any of these instead of
requesting a change:

- describes a problem
- asks a question
- thinks out loud

Report the assessment and stop. Do not apply a fix until the user asks. If the
request seems mistaken or a better approach exists, say so in one sentence and
continue with the task as asked. Never silently narrow, widen, or transform it.

Prefer a direct and simple solution over abstractions or wrapper scripts when one
exists. If the user rejects an approach, step back and ask what direction they
prefer instead of proposing increasingly complex alternatives.

## Preparation and proof

Read each shared reference below when its event first occurs, including on small
tasks that do not need a full playbook. Give delegates the paths their task needs.

- Before writing, editing, or debugging, and before searching files, handling
  credentials, or managing Python packages:
  `~/.agents/playbooks/references/preparation.md`.
- Before debugging, changing configuration or a service, testing an integration,
  or claiming a result: `~/.agents/playbooks/references/evidence.md`.
- Before waiting, running a long job, or controlling a service, and when a
  process exits unexpectedly:
  `~/.agents/playbooks/references/process-handling.md`.
- Before choosing between tools, libraries, designs, or approaches:
  `~/.agents/playbooks/references/comparisons.md`.
- Before working from a Bead in a repository that already uses Beads:
  `~/.agents/playbooks/references/tracking.md`.
- Before delegating an existing task record or deleting scratch artifacts:
  `~/.agents/playbooks/references/tracking.md`.

Do not initialize Beads in a repository that lacks it.

Before writing, identify the applicable checks and read the relevant authoring
guidance and configured rules. Pass the applicable constraints and source paths
to delegates. Keep requirements in the configuration files that define them
instead of copying them into global instructions.

After the final edit, run applicable scoped checks and exercise changed behavior.
If the assignment leaves verification to the parent, report the checks to run
instead.
Report observed results, and identify unverified behavior and component-only
checks. Configuration and service changes require proof that the running process
loaded the change.

Playbooks and principles do not grant permission or override active instructions
or required skills.

## Environment

Never commit directly to a default or shared long-lived branch (`main`, `dev`, or
the repository's equivalent). All work happens on a dedicated branch created off
the appropriate base. Integrate through a pull request, never by pushing to the
default branch. If the working tree is already on such a branch, create and
switch to a new branch before making changes. For Git work, `skill://git-workflow`
governs integration into protected branches.

Never run `find /` or any recursive filesystem scan from `/`, `~`, or `$HOME`.
Scope all filesystem searches to a known directory. Git repositories live at
`~/projects/<org>/<repo>`, so scope project lookups there.

Use `uv` for all Python package management.
