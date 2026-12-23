# Autonomous run

Use this when the user asks you to finish a goal without further steering, such as "keep going until it passes" or a queue to work through while the user is away. A question, a discussion, or a request for a plan does not start a run. The request alone sets the authority for unattended work.

Read the [contract](contract.md), [preparation](references/preparation.md), [evidence](references/evidence.md), [process handling](references/process-handling.md), and [tracking](references/tracking.md) references. Related principles:

- [Sequence verifiable units](principles/sequence-verifiable-units.md)
- [Never block on the human](principles/never-block-on-the-human.md)
- [Prove it works](principles/prove-it-works.md)
- [Fix root causes](principles/fix-root-causes.md)
- [Guard the context window](principles/guard-the-context-window.md)

## Inputs

- The goal, the repository or system in scope, and what the request authorizes: edits, commits, pushes, PR work, external calls, spend.
- The exit condition as a checkable statement, such as a named test passing, a reproduction no longer failing, a queue of named items finished, or a visual difference of zero.
- Stop conditions the user gave: budget, deadline, items reserved for the user.
- Whether the session can wake itself after the current turn ends.

## Steps

1. Write the exit condition before the first change. If the request leaves it open and no experiment can settle it, ask that one question and continue with work that does not depend on the answer.
2. Confirm that each check in the exit condition can run here, and run it once to record the starting state.
3. Choose how to wait. Use only a wake or background-job mechanism the harness documents, and prefer an event over a timer. If the session cannot wake itself, say so before the first iteration and work only while the turn is active. Do not write self-waking scripts.
4. Each iteration, make the smallest change the evidence justifies, verify it against the exit condition, and record what moved. Finish and check one unit before starting the next.
5. Keep a change that advances the goal. Remove your own speculative changes that did not help. Leave changes you did not make alone.
6. Commit verified checkpoints when the request authorizes the edits, following `skill://conventional-commits` and `skill://git-workflow`. Investigation and planning are not committed.
7. Handle discoveries by scope. A problem that blocks the exit condition and sits inside the authorized scope is yours to fix, such as a flaky check that this change introduced. Report any other blocker with its evidence and leave it unfixed. Leave unrelated problems alone.
8. Record each iteration in the existing task record, including what changed and the check result. Note whether the exit condition moved. In a repository that uses Beads, follow `skill://beads-workflow`.
9. When progress stalls, change the approach: re-read the evidence, check the premise, or try a different hypothesis. A stall is no reason to weaken the exit condition. After three hypothesis-and-check cycles without a root cause, end the run and report what you know and what you don't, per [evidence](references/evidence.md). This limit overrides the instruction to keep going.

## Method handoffs

- A bug or unexpected result: `skill://systematic-debugging`, or [bug fix](bug-fix.md) for the full procedure.
- New behavior: the design gate in `skill://brainstorming` still applies unless an approved design already covers it.
- An approved plan: `skill://executing-plans` or `skill://subagent-driven-development`.
- Before claiming completion: `skill://verification-before-completion`.

## Conditions

- Ask before an irreversible action, a cost or publication the request did not cover, a product or taste decision, or a move outside the scope.
- Ask through the channel the harness gives for a user who is away, and keep working on whatever the question does not block.
- A real dead end ends the run. Report what you tried, what blocks progress, and what would unblock it.
- A halt from the user stops all writes at once. Report the state and wait.
- A wait of one or two minutes without a result calls for a status report and a check that the process or resource exists and is advancing, as in process handling.

## Evidence and completion

The run is complete when the exit condition holds, checked after the final edit. A narrower or relaxed condition counts as unmet. Report the run as failed.

Report the exit condition, the iterations run, what you kept, what you discarded, the final check results, decisions waiting on the user, and anything not exercised.
