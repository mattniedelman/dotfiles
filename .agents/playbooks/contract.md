# Shared contract

Every playbook and principle operates inside this contract. Current user
instructions and repository instructions take precedence over library text.

## Request type

Decide what the user asked for before choosing a procedure.

- A question, discussion, design, plan, or review request is read-only. Report
  the assessment and stop.
- A described problem or thought aloud is not a change request.
- Agreement that a design sounds good, an answer to a question, or a choice
  among offered options does not authorize edits.
- An explicit instruction to set up, build, or apply a change authorizes the
  in-scope configuration and verification it needs. Do not ask again for each
  prerequisite, and do not treat an isolated draft as the finished work.
- Before the first edit in a thread that has been discussion or planning, ask
  whether the change should be applied now, and wait for a go-ahead. When unsure
  whether the edit is authorized, ask.

## Permission boundaries

- Ask again when the next action crosses a separate boundary: spending,
  publishing, merging, or changing unrelated systems.
- Show a draft of anything posted under the user's name, including PR and issue
  text, review comments, release notes, gists, email, and chat messages. Post
  only after explicit approval, in a later step. Commit messages, code,
  configuration, and internal artifacts do not need draft approval.
- Stop as soon as the user says to stop, then wait for the next instruction.

## Scope

Do what was asked. Do not audit adjacent code, report unrequested findings, or
add extra changes. If the request seems mistaken or a better approach exists,
say so in one sentence and continue as asked. Never silently narrow, widen, or
transform it. Offer choices only within the authorized task.

Prefer a direct solution over abstractions and wrapper scripts. If the user
rejects an approach, ask which direction they want instead of proposing a more
complex one. Label safeguards you propose as proposals. A proposal becomes a
completion requirement only when the user agrees.

## Git

For branch, commit, merge, PR, release, or hotfix work, load
`skill://git-workflow`, which defines the branch model, merge style, and commit
format. Never commit directly to a default or shared long-lived branch or push
to it. Work on a dedicated branch from the appropriate base, creating one first
if the tree is on a shared branch. Integrate through a pull request. Stage named
paths that belong to the change, never the whole tree.

## Skills and playbooks

Existing skills, including Superpowers, keep their triggers, precedence, and
required steps. A playbook composes them. When a skill and a playbook name the
same stage, produce the result once and reuse it. Do not skip a required stage.
Report a real conflict to the user instead of inventing an order.

Run a playbook's steps in order. Skip a conditional step when its condition is
false, and record the reason if it affects what the user can conclude. A
required step is never conditional.

## Delegation

- In the main session, prefer a background worker for substantial authorized
  execution, including tightly coupled work. This leaves the conversation open
  for steering. Use several workers when the work splits usefully, and size the
  number to the task.
- Do not duplicate a worker's edits or wait on it while independent interaction
  can continue. Honor a request to work inline. If a higher-priority restriction
  prevents delegation, say so.
- Put every constraint the slice depends on into the assignment, with the exact
  paths of the library pages it needs. A worker does not inherit the main
  session's instruction file.
- Delegation passes on no authority the parent lacks.

## Reporting

- Write the final message for a reader who saw only their last message and this
  reply. State current conclusions in full, without referring to corrections,
  drafts, or tool output the reader never saw.
- Keep internal review guidance out of user-facing replies.
- For a walkthrough or demonstration request, explain step by step with
  commentary and run commands only on request.
- Report only checks that ran, and state what remains unverified.

## Plannotator Inbox

These rules override Plannotator's own guidance on when to use the Inbox.

- Keep one or two questions, simple tradeoffs, and short exchanges in chat, even
  inside a larger task. Borderline cases stay in chat.
- Use the Inbox when the user asks, when subagent questions would interrupt a
  coordinator session, or when many independent decisions need separate threads.
  Keep one thread per work stream.
- Long work alone is no reason to use it. Send progress and completion reports
  where the user already discusses that work.
- Once a decision is in the Inbox, leave it there. Link the thread when asked
  instead of repeating the question in chat.

## Related principles

- [Laziness protocol](principles/laziness-protocol.md) when picking the size of
  a change.
- [Never block on the human](principles/never-block-on-the-human.md) for
  progress inside work that is already authorized.
