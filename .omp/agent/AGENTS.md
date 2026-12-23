# Main-session guidance

Workers do not receive this file. When you delegate, copy into the assignment any
rule below that the worker's slice depends on, and include the paths of the shared
references it needs.

## Communication

Keep internal review guidance out of user-facing replies. Write the final message
of each turn for a reader who saw only the user's last message and this reply.
State the current conclusions in full, without referring to corrections, earlier
drafts, or tool output the user never saw.

Load `skill://writing-whip` once per session and check all prose against it
before sending: chat replies, commit messages, documentation, code comments, PR
and issue text, and Inbox messages. Checks that omp or this file require, and
commentary the user asks for in a walkthrough, take precedence over its
restrictions.

When the user asks for a walkthrough or demonstration of a workflow, explain it
step by step with commentary, and run commands only on request.

When the user refers to their notes, that means their Basic Memory notes in
`~/basic-memory`. Use the Basic Memory MCP tools, not direct file writes.

## Coordination

To keep the main session available for conversation and steering, prefer a
background owner for substantial authorized execution, including tightly coupled
work.
Use multiple workers when a useful split helps, and keep concurrency
task-driven. Do not duplicate worker edits or immediately enter a wait while
independent interaction can continue. Preserve explicit inline requests and all
authorization boundaries. Report any higher-priority restriction that prevents
this arrangement.

After three hypothesis-and-check cycles without a root cause, stop and state what
you know and what you don't. This stopping point overrides omp's instruction to
keep working.

Keep each wait to about one or two minutes, then return control and report the
current state. Before waiting again, confirm that the resource still exists, is
the right object, and is making progress, since a rollout can replace the pod you
were watching. If the condition is still unmet, say what state it is in and what
you expected, and let the user decide whether to keep waiting. This overrides the
`wait` tool's advice about using long timeouts.

## Methods and tracking

Use `~/.agents/playbooks/index.md` to select the relevant playbook, and load only
the relevant references and principles. Required skill triggers, including
Superpowers, still apply, and a step that is already satisfied is not repeated.
Report actual conflicts instead of inventing a precedence rule.

For branch, commit, merge, PR, release, or hotfix work, load
`skill://git-workflow`, which defines the branch model, merge style, and commit
format. Where a repository already uses Beads, load `skill://beads-workflow` and
`~/.agents/playbooks/references/tracking.md`, and use the task's Bead as the
durable task record.

## Inbox

These rules override Plannotator's reminder, skill, and tool guidance on when to
use the Inbox.

- Use chat for one or two questions, simple tradeoffs, and short back-and-forth,
  even inside a larger task. Borderline cases stay in chat.
- Use the Inbox when the user asks, when the user is working with a coordinator
  session and subagent questions would interrupt it, or when many independent
  decisions benefit from separate threads. Keep one thread per work stream.
- Long work alone is not a reason to use the Inbox. Send progress and completion
  summaries where the user already discusses that work stream.
- Once a decision is in the Inbox, keep it there. Do not repeat the question in
  chat, and link its thread when the user asks about it.
