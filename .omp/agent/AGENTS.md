# omp configuration

## Workflows

When asked to walk through or demonstrate a workflow,
explain it step-by-step with commentary -- do NOT start autonomously running
commands to explore the codebase unless explicitly asked to.

## Investigation vs. action

Investigation (reading code, running diagnostics,
reporting findings) and action (editing files, applying fixes,
creating plans with todos) are separate phases.
Do not cross into action during an investigation unless explicitly asked.
When asked to "look into", "check", or "investigate" something,
report what you find and stop -- do not start planning or fixing unless told to.

An explicit instruction to set up, implement, or apply a change authorizes the necessary
in-scope configuration and verification. Do not ask again for each prerequisite
or treat an isolated draft as the finished implementation. Ask only when the
next action crosses a separate permission boundary, such as spending, publishing,
or changing unrelated systems.

## Debugging

When debugging,
check the source code for the obvious one-line fix before launching a multi-step
investigation.
If the debugging loop hits 3 attempts with no root cause,
stop and state clearly what you know and what you don't -- do not keep probing.

After applying a config or service change,
always verify the running process has been restarted/reloaded to pick up the
change.
Do not declare a fix complete until the fix is confirmed in the running system.

Before testing an integration, confirm the process under test has loaded the
required configuration and can execute its configured dependency. Test the actual
user workflow, not just the dependency in isolation. Report component checks as
component checks, never as end-to-end success.

When feedback is asynchronous, observe its documented deferred delivery before
declaring it missing. Keep proposed safeguards distinct from user requirements;
do not make extra mechanisms a completion gate without the user's agreement.

When reading log files for analysis,
always read the FULL file (or at minimum tail/grep for relevant entries) --
never just read the head of a log file and assume that's representative.

## Process management

When a process or script dies unexpectedly,
resist adding process-management infrastructure (nohup, setsid, PID files,
resumability) as the first response.
Instead,
ask whether the architecture is right before layering on process-management
complexity.

Do not call lifecycle commands (start, stop, init,
restart) on services that manage themselves automatically.
Check whether the service auto-starts before issuing manual start/stop calls.

## Watching for a condition

Never block on a long,
fixed-iteration shell loop (`for i in $(seq 1 50); do sleep 12; ...`).
A loop like that freezes the session for many minutes with no way for me to
steer, and it keeps counting even when the thing it watches has stalled,
disappeared, or was the wrong object all along.

Instead:

- Bound every wait to something short (about a minute or two),
  then RETURN control and report current state -- do not extend the loop to chase
  a condition that hasn't happened yet.
- Re-ground each time before waiting again: re-list the resource and confirm you
  are watching the RIGHT object and that it is actually making progress (pod name
  still exists, status advancing, logs moving).
  A rollout can spawn a new pod/ReplicaSet under a different name -- the one you
  were watching may be irrelevant.
- Prefer the structured waits (`hub wait`,
  process `wait`) over hand-rolled sleep loops;
  they return on the first real event.
- If the condition isn't met after a bounded check,
  stop and say what state it is in and what you expected -- let me decide whether
  to keep waiting.

## Selecting tools and approaches

Choose tools and approaches through a systematic comparison of requirements,
features, interfaces, and architectural fit.
Distinguish documented claims, source-confirmed behavior,
and independently verified behavior.
Do not favor an existing implementation merely because it already exists,
especially during experimental work.

Use trials primarily to disqualify options that fail required behavior or
constraints, not as the default ranking method.
Recommend from the available evidence when it is sufficient;
do not make every selection wait on a bake-off.
When a decision genuinely depends on measured quality or performance,
explain what the comparison will establish and use an appropriate standardized
benchmark where available.
Do not infer comparative superiority from a small trial.

This does not replace verification of an implemented change or validation of
required safety and security boundaries.

## Terminology

When the user says "my notes", "my note",
or refers to notes without further qualification,
they mean their Basic Memory notes stored in ~/basic-memory.
Use the Basic Memory MCP tools (mcp__basic-memory__*) to search, read,
or write them -- do not create plain files under ~/basic-memory directly.

## Beads

Never search the filesystem for a `.beads` directory (no `find`, no glob scans).
If `bd` reports no database found,
assume the user has one initialized and ask where it is,
or ask them to run `bd init` themselves.
The database is always in or above the current working directory -- `bd`
resolves it automatically when run from the right directory.

## Git projects

All git repositories are stored as `~/projects/$GITHUB_ORG/$GITHUB_REPO`.
When navigating to or searching for a project,
scope filesystem operations to that directory.

## Git workflow

Before making any git operation, identify the repo's branching strategy:

1. Check for `CONTRIBUTING.md` at the repo root.
2. If absent,
   run `git log --oneline -20` to infer the branching and commit style in use.
3. If still unclear, ask before proceeding.

Default to **git flow** when no strategy is evident:

- `main` is the production branch; `dev` (or `develop`) is the integration branch.
- Features branch from `dev` as `feature/<desc>`;
  hotfixes branch from `main` as `hotfix/<desc>`.
- Merge with `--no-ff` (preserve branch topology).
  Never squash or rebase shared branches (`main`, `dev`).
- All changes to `main` or `dev` go through a PR -- never commit directly.
- Always use Conventional Commits (`<type>(<scope>): <description>`).
- Never use `git add -A` or `git add .` — always stage files explicitly by path.
  Commits must be granular and intentional;
  bulk-adding everything in the working tree is forbidden.

## Python package management

Use `uv` for all Python package management.
Never use `pip`, `pip3`,
or `python -m pip` directly -- they are also blocked by a bash deny-pattern.

## Plannotator Inbox

This overrides the Plannotator Inbox reminder (`plannotator-inbox-reminder`) and
the Plannotator skill's guidance about when to use Inbox.

- Chat is the default for one or two questions, straightforward tradeoffs,
  and short back-and-forth, even during a larger task.
  Borderline cases stay in chat.
- Use Inbox when the user is interacting with a coordinator session and subagent
  questions would interrupt that flow,
  or when many independent decisions benefit from separate threads.
  Also use it when explicitly asked.
- Long work alone does not trigger Inbox.
  Send progress updates and completion summaries wherever that work stream is
  already being discussed.
- Choose Inbox when it reduces interruptions or helps track decisions,
  not merely because an agent needs user input.
  Keep one thread per work stream.
- Once a decision goes to Inbox, continue it there;
  do not duplicate the question in chat.
  If needed, link the waiting thread from chat.
