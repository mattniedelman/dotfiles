# Land verified PRs

Use this when the user asks to merge or land existing PRs. Verify each one independently, hand only the verified run to integration, and confirm what merged.

`skill://git-workflow` governs integration. Never merge into `main` or `dev` from the conversation, whether locally, through the hosting API, by queueing, or by arming auto-merge. The user or the approved external process performs those merges. For another target, merge only when the user authorized that target and repository rules permit it. Releases, tags, publication, and deployment each need their own authorization.

Read the [contract](contract.md), [preparation](references/preparation.md), [evidence](references/evidence.md), and [process handling](references/process-handling.md) references. Related principles:

- [Prove it works](principles/prove-it-works.md)
- [Make operations idempotent](principles/make-operations-idempotent.md)
- [Sequence verifiable units](principles/sequence-verifiable-units.md)

## Inputs

- The PR chain bottom to top, with each head branch and SHA, base branch and SHA, and the destination repository and branch. Leave unrelated PRs alone.
- The integration process, required checks, approvals, and merge method.
- What the request authorizes, including any external process it names.

## Steps

1. Inspect pending auto-merge requests and queue entries on the chain. If one would merge an unverified revision, report it at once. Cancel it when authorized, and confirm the cancellation.
2. Verify each PR with an agent that did not write the code, in its own worktree. The verifier runs the change the way a user would, parent against head, and returns pass, pass with notes, or fail. Green CI and an approving bot review do not replace this run.
3. Record for each verdict the head SHA, base SHA, base branch, and `git patch-id --stable` of the base-to-head diff. Post a verdict on the PR only after the user approves the text.
4. Select the contiguous run of passing PRs from the bottom. The first PR without a pass ends the run. A verified PR above it waits. One that neither holds nor needs the lower code can move to the base branch with authorization, and then needs a new verdict.
5. Before handoff, check that each verdict still describes the code. Compare patch identifiers between the verified and current heads. For a changed patch, rerun the affected verification and review. For an unchanged patch on a new base, confirm that the behavior still applies to the destination and its dependencies. Rerun required checks and mergeability after any change to a branch or base.
6. Hand the run to the user or the approved process, bottom first, with the verified head of each PR and the required merge-commit method and conventional message. Where you hold authority for a non-protected target, merge one PR at a time. Confirm the base first, and use a server-side head condition such as `gh pr merge <pr> --repo <owner/repo> --merge --match-head-commit <sha>`. If no server-side head condition is available, stop at merge-ready.
7. Do not change any branch or base in the run during a merge.
8. Confirm each landing before the next: the host reports the PR merged into the destination branch, and a fetch shows the merge commit in its history. Treat a queued or accepted request as pending.
9. After a lower PR merges, update the next PR's base only with authorization, then repeat step 5 for it. Do not rebase or force-push shared branches.

## Conditions

- Never change protection settings, use an administrator override, or work around a required approval.
- Classify a stalled landing before acting. Conflicts and stale bases go to the branch owner, failing checks and threads go to [babysit](babysit.md), approvals wait, and an unknown state does not permit a merge.
- If state contradicts the verified record, stop the chain and reconcile. Examples are a new head, a different base, and an early merge.
- If nothing can watch a pending landing after the turn ends, do not arm a queued or automatic merge. Say that nothing watches any pending request.
- Extending the run past the last verified PR starts again at step 1.

## Completion

Count a PR as merged only after that confirmation. Report:

- the verified run and its top PR
- each verdict and who produced it
- pending requests found or canceled
- what merged and how you confirmed it
- what awaits the user or external process
- what the next unverified PR needs
