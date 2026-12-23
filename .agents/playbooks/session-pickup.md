# Session pickup

Find the resume point from the prior trail and continue from there. Do not repeat completed work.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md), [tracking](references/tracking.md), [process handling](references/process-handling.md). Load a principle when it applies:

- [Prove it works](principles/prove-it-works.md)
- [Make operations idempotent](principles/make-operations-idempotent.md)
- [Guard the context window](principles/guard-the-context-window.md)

## Trigger

The user asks to resume, continue, or take over work from an earlier session or another agent, or to judge how an earlier run went.

## Prepare

Find the trail in this order, and stop once it gives a resume point:

1. A checkpoint the user named, or one left by [pause safely](pause-safely.md). Open every artifact it links.
2. Tracker entries for the work, per [tracking](references/tracking.md).
3. Repository state, including the branch, worktree, commits, and uncommitted changes.
4. Session history: `session://` and `history://`, or the eval `archive` namespace, where the session provides them. If a restricted worker lacks history access, request the transcript from the parent or user. Include transcripts from a previous harness when the work started there. Search within the project's history, not the home directory.

A missing, unreadable, or changed checkpoint is a gap to report. Do not treat it as proof that nothing was saved.

## Steps

1. Reconstruct the state: branch and worktree, base, what landed (`git log`, `git diff` against the base), open tasks, running jobs, and decisions made.
2. For claims about what the user decided, find the original words when exact scope matters. Record the source pointer and speaker. Agent summaries and their copies are one chain of evidence.
3. Recover authorization separately. Permission given for one action in an old session does not extend to a new action, publication, or spend.
4. Compare planned with done and state the resume point. Keep completed investigations and reproductions, and recheck only claims that affect remaining work.
5. Verify inherited claims against the original goal on the real artifact. A passing self-report is not evidence.
6. Before repeating any operation with side effects, check whether it already happened.
7. Choose the outcome and route remaining work to the matching playbook. Outcomes:
   - continue execution
   - finish a pending recommendation
   - ratify or override a prior conclusion
   - review a failed run

## Conditions

- Files changed since the trail was written: treat the changes as the user's and adapt to them.
- A background process may still be running: confirm its identity and progress before starting another.
- The trail conflicts with the repository: the repository shows current state, the user's words show intent. Surface a conflict that affects the next step.
- The trail ends in an open question for the user: ask it again with its context, and do not assume the answer.

## Done when

The reply states:

- where the previous work stopped
- what you inherited
- what you rechecked or redid, and why
- the resume point
- the outcome

After that, follow the routed playbook.

## Permissions

Reading history and repository state is within the request. A request to review a prior run is read-only. A request to continue has the original task's scope and no wider.
