# Visual parity

Use for an explicit request to reproduce an existing appearance exactly, such as a framework or component migration or a restyle that must look unchanged. Matching one build to another also counts. The baseline is the specification. A request to change the design is [feature](feature.md); a request to judge a design is [read-only review](read-only-review.md).

Read [the contract](contract.md), [preparation](references/preparation.md), and [evidence](references/evidence.md).

## Inputs

- The reference build or approved images, and the target.
- Components, states, viewports, themes, locales, and interaction states that count.
- The tolerance. The default is zero pixel difference; a looser one needs the user's agreement.

## Procedure

1. Build the baseline before changing any code. Capture screenshots of each component across its states from the current build, and the matching target when comparing two. Use the project's existing visual regression tool first, then [skill://visual-exploration](skill://visual-exploration) with a plain image diff. Without a baseline there is no parity claim.
2. Prepare the measurement by fixing capture conditions: viewport, device scale factor, fonts, data, clock, animations, network responses, and scroll position. Capturing the untouched baseline twice exposes noise to remove before trusting a diff ([build the lever](principles/build-the-lever.md)).
3. Where it is unclear whether the harness can detect a change, alter one style in a scratch copy and look for it in the diff. Use this and the repeated capture as measurement preparation within the authorized task.
4. Hold these rules: do not edit the harness or the baseline to make a diff pass, and do not restructure a component for the same reason. A baseline that looks wrong goes to the user.
5. Migrate shared primitives first, as a blocking phase. Then take components one at a time, or in parallel with one owner and one worktree per component ([separate before serializing](principles/separate-before-serializing-shared-state.md), [skill://using-git-worktrees](skill://using-git-worktrees)). Each delegate receives the baseline, the capture settings, and the rules in step 4.
6. After each component, run the image diff under the same capture conditions. A nonzero diff is a failure. Inspect the changed pixels to find the cause, then fix the component code ([fix root causes](principles/fix-root-causes.md)). Repeat until the diff is zero or the remaining difference is one the user accepts.
7. Check behavior and accessibility beyond the screenshot comparison. Drive focus, hover, keyboard order, scrolling, and responsive breakpoints.
8. Close with [skill://verification-before-completion](skill://verification-before-completion) and order commits per component ([sequence verifiable units](principles/sequence-verifiable-units.md), [skill://conventional-commits](skill://conventional-commits)).

## Conditions

- Rendering differs across machines or browsers: capture baseline and target in the same environment and state it.
- Font, antialiasing, or animation noise persists: stabilize the capture. Masking a region or raising the threshold needs the user's agreement and is reported.
- A state cannot be reached: list it as unverified.
- A large migration uses [multi-phase plan](multi-phase-plan.md) for sequencing.

## Completion evidence

- Each component and state with its diff result, taken after the final edit.
- Baseline and harness location, capture settings, accepted differences, unverified states, and remaining components.

## Permissions

The request authorizes the migration and local captures. Separate authority is needed to update baselines, publish images that hold private data, open a PR ([opening a PR](opening-a-pr.md)), or merge.
