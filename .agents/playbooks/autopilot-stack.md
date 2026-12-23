# Autopilot stack

Use this when the user asks for autopilot on a set of PRs that stops at verified. The user receives the PRs unmerged. It suits work where some PRs build on others.

Follow [autopilot full](autopilot-full.md) for inputs, go-ahead, ownership, verdicts, supervision, and stop handling, with the differences below. Read the [contract](contract.md), [evidence](references/evidence.md), and [tracking](references/tracking.md) references. Related principles:

- [Sequence verifiable units](principles/sequence-verifiable-units.md)
- [Separate before serializing shared state](principles/separate-before-serializing-shared-state.md)
- [Prove it works](principles/prove-it-works.md)

## Inputs

Along with the autopilot full inputs, record the dependency order: which PR builds on which. If the order is unclear, settle it from the code before assigning owners.

## Steps

1. Stack a PR only when it needs another PR's code. Run the others in parallel from the base branch.
2. For a stacked PR, create the branch from the parent PR's branch and set that branch as the PR base. The stack root targets the normal base from `skill://git-workflow`.
3. Assign one owner per PR. Only that owner writes to its branch.
4. Build and verify from the bottom up. A child can progress while its parent is in review, but its verdict depends on the parent head it ran against.
5. Before changing a lower branch, record every affected branch, head, base, and verdict. Check for pending auto-merge or queue entries on the chain. Cancel one only with authorization, and confirm the cancellation. Otherwise report it and stop before pushing.
6. After a lower branch gets a new head, merge it into each child in order. Do not rebase or force-push published branches.
7. For each child, compare the base-to-head patch with the verdict record, using `git patch-id --stable`. An unchanged patch can keep its review after you confirm that the new parent code does not change the behavior the verdict covered. Verify again when the patch changed or the answer is uncertain, and rerun required checks on every new head.
8. Record head SHA, base SHA, base branch, and patch identifier with each verdict.

## Handoff

- Stop when each PR is verified and green at its current head. Hand the set to the user with the landing order.
- Do not merge, queue, arm auto-merge, or retarget. If the user later asks to land the stack, start the [landing playbook](shipping.md).
- After the handoff, push nothing without a new go-ahead from the user. State this rule in every delegate brief and scheduled check.

## Conditions

- A blocked parent blocks the PRs above it from being called complete. Report each with its own state.
- A child that turns out not to depend on its parent can move to the base branch with authorization. It needs a fresh verdict because the old one ran with the parent's code.

## Completion

Report the stack bottom to top: each PR's link, base, head, verdict and verifier, check state, pending user or reviewer actions, follow-ups, and anything not exercised.
