# Autopilot full

Use this when the user asks you to run a queue of changes to merge-ready. Build and verify each change as its own PR. You coordinate and judge the results. Each PR has one owner, and an agent that did not write the code verifies it. Integration belongs to the user or to an approved external process.

For PRs that build on each other with no landing step, use [autopilot stack](autopilot-stack.md).

Read the [contract](contract.md), [preparation](references/preparation.md), [evidence](references/evidence.md), [process handling](references/process-handling.md), and [tracking](references/tracking.md) references. Related principles:

- [Prove it works](principles/prove-it-works.md)
- [Separate before serializing shared state](principles/separate-before-serializing-shared-state.md)
- [Make operations idempotent](principles/make-operations-idempotent.md)
- [Outcome-oriented execution](principles/outcome-oriented-execution.md)
- [Guard the context window](principles/guard-the-context-window.md)

## Inputs

- The queue of items with scope and acceptance criteria for each.
- Items the user keeps, and PRs outside the queue. Both stop at merge-ready and are not changed further.
- The actions authorized for the program: commits, pushes, PR creation, replies, spend.
- The repository rules, required checks, review requirements, and integration process.

## Steps

1. Get the go-ahead. A request to state the plan is not a go. Tell the user the number of owners, the planned verifiers, and the fix limit. If there are more than three owners and the request did not name that size, wait for approval of the size.
2. Record the objective, queue, authority, and gates in the existing durable task record, such as Beads. A later turn or a replacement agent can then resume from it.
3. Give each owner one PR and an isolated worktree, following `skill://using-git-worktrees` and `skill://git-workflow`. Run independent items in parallel from the base branch with `skill://dispatching-parallel-agents`. Owners never merge.
4. Require each owner to record its progress as it goes: decisions, finished units, head SHA, and verification results. Assume a session can end at any time. Push finished units only when pushing is authorized.
5. The owner builds the change under the matching playbook and runs the checks for the touched paths on the committed head. It removes noise from the diff before any full verification. Reviewers then judge finished code.
6. Open the PR early when authorized. CI then runs alongside the work. The title and body need the user's approval first, as in [opening a PR](opening-a-pr.md).
7. The owner handles CI and review feedback under [babysit](babysit.md) and reports each new head.
8. Verify each PR once its code is ready, with an independent agent through `skill://requesting-code-review`. The verifier reruns the relevant checks and audits the diff. It also exercises the changed behavior where users meet it. Add verifiers only for distinct risks or interfaces.
9. Present each merge-ready PR with its verdict and pinned head SHA, then give the next item to a fresh owner.

## Verdicts and updates

- A verdict covers one patch against one base. Green CI covers one head.
- Block only on a demonstrated problem:
  - a bug a user would hit
  - a failed required check
  - a published document the PR made wrong

  A problem the base already has does not block unless the PR copies it or newly reaches it. Record other findings as follow-ups.
- Brief reviewers to limit findings to what the diff breaks. Run mutation or fuzz campaigns only on request.
- After new behavior, a redesign, or a large new diff, verify the whole PR again. After a conflict resolution or minor fix, verify the change at the new head. A wording-only change does not need a new behavior run.
- Allow two fix rounds per PR. If a blocking finding remains after the second, stop that PR, report it blocked with evidence, and let the user choose another round, a narrower PR, or closing it.
- Bring in base changes by merging the base into the working branch, as `git-workflow` describes. Do it only when the base affects the patch:
  - a conflict
  - a file both sides changed
  - a changed caller or dependency
  - a changed check

  Rerun the affected checks. Never force-push.
- Anything that loosens a gate, such as a raised budget, an allowlist entry, or a disabled check, needs the user's explicit approval. Never give or bypass an approval the forge enforces.

## Supervision

Record each delegate's identifier, task, and expected duration. Judge progress by side effects such as commits, files, and check runs, since status text can hide a stuck agent. Replace an agent that errors or shows nothing new well past the expected time, after confirming that it no longer writes to the worktree. An agent waiting for an answer is not stuck.

Use periodic checks only through a scheduling mechanism the harness documents. Without one, do not run unattended work. State that limit before starting the first owner.

A stop or hold from the user means zero writes for every owner. Each reports its position and waits.

## Completion

Every queue item is merge-ready with a current verdict, or is reported blocked. Report each PR with its link, head, verdict, checks, gate decisions, open questions, follow-ups, and what was not exercised. Claim a merge only after the host confirms it.
