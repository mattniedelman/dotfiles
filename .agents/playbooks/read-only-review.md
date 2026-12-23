# Read-only review

Report defects and risks in a change, design, or document without altering it.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md), [comparisons](references/comparisons.md). Load a principle when it applies:

- [Attack the premise](principles/attack-the-premise.md)
- [Boundary discipline](principles/boundary-discipline.md)
- [Test behavior](principles/test-behavior-not-implementation.md)
- [Prove it works](principles/prove-it-works.md)

## Trigger

The user asks to review, audit, or give an opinion on a diff, commit, branch, pull request, plan, or page. "Review and fix" also asks for code changes: review first, then follow the matching change playbook.

## Prepare

1. Pin the target: base and head revisions, or the file version. Say which uncommitted changes are included.
2. Read the requirements the work claims to meet, and the repository's review and style rules.
3. Choose the method by request:
   - Code diff: `skill://open-code-review`. Respect spend limits, because it calls a configured model provider.
   - Review gate while building: `skill://requesting-code-review`.
   - Structural or security patterns: `skill://opengrep`.
   - Domain model: `skill://domain-model-lint`.
   - Documentation: the style owners listed in [documentation](documentation.md).
4. Give a delegated reviewer the target, requirements, and constraints, not the session history.

## Steps

1. Read the whole change and enough surrounding code to judge it: callers, contracts, tests, and configuration.
2. Check in this order:
   - whether it meets the requirements
   - correctness and error paths
   - security and data handling
   - compatibility
   - performance
   - maintainability
3. For each candidate finding, trace the path that triggers it. Drop or label what you cannot support.
4. Run a probe only when it leaves the reviewed work and shared systems unchanged.
5. Verify delegated and tool findings against the source before reporting them.
6. Order findings by impact. Give each a location, the triggering condition, the consequence, and a suggested direction.

## Conditions

- No material findings: say so and list what was covered. Do not invent findings.
- Part of the target was skipped or a tool failed: report the gap. Do not present partial coverage as complete.
- A problem lies outside the reviewed change: mention it only if it affects the change.
- If the base branch moved, state the revisions you reviewed.
- Method gates require fixes before proceeding: report that they apply to the author's next step, and do not edit.

## Done when

The reply gives the revisions reviewed, a verdict, ordered findings with `path:line` evidence, inferences labeled, and coverage gaps.

## Permissions

No edits, fixes, commits, approvals, or merges. A review comment or approval posted under the user's name needs a draft and explicit approval first.
