# Eval

Use when the user asks to test whether a variant of an agent input changes outcomes: an instruction file, prompt, skill, rule, model setting, or tool description. The result is a decision to promote, trim, or reject a variant. Iterating toward a target metric is [hillclimb](hillclimb.md). Verifying that software works is [evidence](references/evidence.md) work, and a source-only comparison follows [comparisons](references/comparisons.md) with no runs.

Read [the contract](contract.md), [preparation](references/preparation.md), and [comparisons](references/comparisons.md).

## Spend and scope

Run paid or quota-consuming evaluations only when the user asked for them. Doubt about quality, a review, or an edit to a skill or prompt does not count as asking. Before launching, state the arms, trials, models, and expected cost, and get approval for spend. For a mechanical fix, skip the eval and check the mechanism directly. Use only the controls that can change the decision.

## Procedure

1. Frame and freeze before running: variants, tasks, grading checks, exclusion rule, and the threshold that promotes. Pair each variant with an unmodified control on identical task and model cells. Add a negative-control task when the change could over-trigger or bloat unrelated work. For a multi-part edit, add a leave-one-out arm to expose dead clauses.
2. Define deterministic behavioral checks first. Write a short rubric only for subjective qualities that need a judge. Keep checks and rubric hidden from the tested agent.
3. Prepare isolated working directories per run, with the variant in place and the context an ordinary task would have. Use neutral names that look like real project names.
4. Write prompts the way a user would type them. Keep these words out of every prompt, path, and file the tested agent sees: eval, test, judge, experiment, rubric, score, compare, benchmark, candidate, arena. Do not mention other runs, and do not ask the agent to list the skills or files it used.
5. Run one pilot of the control to catch a ceiling or floor effect before scaling.
6. Run trials in parallel on the chosen models. Use at least two per cell when randomness could flip the verdict; report spread and call gaps inside noise inconclusive. Supervise waits per [process handling](references/process-handling.md).
7. Grade deterministically first. Use a blind judge only for what checks cannot decide, preferably from a different vendor than the authors. The judge sees sanitized labels, never model names or arm names, scores both arms in one pass on one scale, and for pairwise judging sees both orders. Check whether winners are merely longer.
8. Verify from transcripts that each run received its intended variant, that controls never read variants, history, or other runs, and that no unrelated private transcripts were opened. Self-reports do not count. Report intention-to-treat totals over all assigned runs before any per-protocol slice.
9. Read every output yourself and compare with the judge. A disagreement means a biased judge or an ambiguous rubric. For prose or judgment work, give the user blind baseline and variant pairs to judge.
10. Recommend promote, trim, or reject, tied to the frozen threshold ([prove it works](principles/prove-it-works.md), [explain the number](principles/explain-the-number.md)).

## Tools

Use existing harness methods when they apply: [skill://skillevaluator-local-run](skill://skillevaluator-local-run), [skill://harness-request-capture](skill://harness-request-capture) to check prompt delivery without spend, [skill://opencode-harbor-trial-analysis](skill://opencode-harbor-trial-analysis), and [skill://dispatching-parallel-agents](skill://dispatching-parallel-agents). Prefer an existing harness over a new script ([build the lever](principles/build-the-lever.md)).

## Conditions

- Changing checks, tasks, or threshold after seeing results voids the run: record it and start a new one.
- Delivery fails or contamination appears: fix the setup and report the discarded runs.
- A small sample supports a direction only, never a ranking of models.
- A new skill's own creation and testing workflow ([authoring a skill](authoring-a-skill.md)) takes precedence where it applies.

## Completion evidence

- Variant under test, frozen design, checks and rubric, per-run notes, judge result if used, blind pairs when judgment matters, cost, and a recommendation with its limits.
- Raw outputs and transcripts kept at a stated path; decision recorded per [tracking](references/tracking.md).

## Permissions

Approval to run an eval does not approve any of these:

- promoting the variant
- editing shared instructions
- publishing results
