# Hillclimb

Use for an explicit request for sustained, iterative improvement of one measurable thing toward a target. A standalone fix is [bug fix](bug-fix.md) or [perf issue](perf-issue.md). Deciding whether one variant does better than a control is [eval](eval.md): an eval ends in a verdict on a fixed variant, while a hillclimb keeps making new changes against a frozen measure.

Read [the contract](contract.md), [preparation](references/preparation.md), and [evidence](references/evidence.md).

Make one change, measure it, and then keep or revert it. Never stack untested changes, and never claim a win from code inspection ([prove it works](principles/prove-it-works.md)).

## Inputs

- The complaint, the metric, the better direction, and the target. Use the user's numbers; otherwise propose and agree them.
- The tests or checks that must keep passing as a regression gate.
- Limits on time, spend, and shared environments.

## Procedure

1. Trace the target and list the workload dimensions that can move the result: data size, history, state, concurrency. Choose a case that reproduces the complaint. Fix the reproduction before tuning anything.
2. Fix one metric and a stop predicate built from the target. An example is at least 50% better than baseline. When noise could end the run early, propose a minimum number of iterations and confirm it with the user.
3. Build the measurement harness from existing tools where possible ([build the lever](principles/build-the-lever.md), [skill://writing-tools](skill://writing-tools) before writing one). Show it separates the slow case from easier ones. Make it print the error count and the amount of work done. Sample enough to clear noise, such as a median of several runs. Then freeze it behind one repeatable command.
4. Record the baseline and a passing regression gate before any change.
5. Keep a decision log outside version control, one row per attempt: id, hypothesis, change, before, after, delta, gate result, kept or reverted, note. Read it before each attempt.
6. Ground each hypothesis in a specific mechanism, such as "defer X off the boot path because it blocks first paint." A hypothesis like "try memoizing" is too vague. For performance metrics, order ideas by the remedy list in [perf issue](perf-issue.md); borrow the order, not its stop rule.
7. Loop, one hypothesis per iteration:
   - Make the change, or delegate it with a tight scope and review the diff ([guard the context window](principles/guard-the-context-window.md)). Independent hypotheses may run in parallel, each in its own worktree ([separate before serializing](principles/separate-before-serializing-shared-state.md)).
   - Measure with the frozen harness and run the gate.
   - Keep it only if the metric moves past noise and the gate passes; otherwise revert all of it.
   - Commit each accepted fix on its own with explicit paths, when commits are authorized ([skill://conventional-commits](skill://conventional-commits)). Log the row either way.
   - Finish verification before the next iteration ([sequence verifiable units](principles/sequence-verifiable-units.md)).
8. On a plateau of several rejections, change category, combine near misses, reread the source, or try a more radical idea before concluding the hill is climbed. Correctness and simplicity matter more than the number ([laziness protocol](principles/laziness-protocol.md)). Revert an improvement that breaks behavior, and keep a simplification that preserves the number.
9. Stop when the predicate holds, or when the remaining ideas cost more than they could gain. Do not relax the predicate to meet it, and do not stop while cheap untried ideas remain. When stuck, say so.

## Conditions

- A change to the harness or workload invalidates earlier rows: rebaseline and log it.
- An unattended run takes its wake mechanism from [autonomous run](autonomous-run.md) and still follows this stop predicate. Never leave a metric loop running without that agreement, and honor a halt at once.
- Paid model calls, load tests, or external services need explicit permission; see [process handling](references/process-handling.md) for long waits.

## Completion evidence

- Metric and target, baseline and final value with percent delta, iterations kept and reverted, one line per accepted change, the decision log path, and the next idea to try.
- Final gate result after the last edit. Preserve durable decisions before deleting scratch files ([tracking](references/tracking.md)).

## Permissions

The request authorizes iterative local edits within scope. By itself, it does not authorize spending, publication, merging, or unattended operation. If a PR is requested, stack accepted commits in landing order and use [opening a PR](opening-a-pr.md).
