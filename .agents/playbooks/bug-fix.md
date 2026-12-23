# Bug fix

Use when the user asks for incorrect behavior to be corrected. A report, a question, or "why does this happen" asks for a diagnosis: investigate, report the cause, and stop until a fix is requested ([investigation](investigation.md)).

Read [the contract](contract.md), [preparation](references/preparation.md), and [evidence](references/evidence.md).

## Inputs

- The observed behavior, the expected behavior, and where the user saw it. Treat the report as fact.
- Version, configuration, and environment that affect the path.
- The active test and check policy.

## Procedure

1. Read the code and source on the failing path for an obvious local cause before building anything elaborate.
2. Reproduce it yourself where the user saw it. Ask the user to reproduce only with a stated reason your tools cannot reach the target. If it does not reproduce, try:
   - synthesizing the trigger
   - tightening conditions
   - adding instrumentation until it appears

   Print only selected non-sensitive fields. Do not dump whole configurations or environments.
3. Follow [skill://systematic-debugging](skill://systematic-debugging). Form candidate causes from the subsystem trace and the local history of the affected lines. Each pass, pick the split that removes the most remaining space, gather runtime evidence, and eliminate. Read logs past their first lines.
4. Confirm the surviving mechanism with runtime evidence before designing the fix ([fix root causes](principles/fix-root-causes.md), [attack the premise](principles/attack-the-premise.md)). A guard that "might help" stays a hypothesis and does not go in.
5. Settle design before code when the fix changes interfaces, ownership, schema, migration behavior, concurrency or transaction guarantees, or deployment or routing contracts, even within one function: use [skill://brainstorming](skill://brainstorming), then [skill://writing-plans](skill://writing-plans) for multi-step work.
6. Write the failing test first with [skill://test-driven-development](skill://test-driven-development) when a cheap local test path exists and policy allows it. Record the failing output. When the test would be expensive, integration-heavy, or unclear, skip it and say why; keep the reproduction itself as the check. A test must catch the consumer-visible bug ([test behavior](principles/test-behavior-not-implementation.md)).
7. Make the smallest change the evidence justifies ([laziness protocol](principles/laziness-protocol.md)). Cover every directly affected caller. Revert any change motivated by a refuted hypothesis.
8. Rerun the original reproduction in the same place after the last edit. Output from a different place or inconclusive output is not a pass. A unit test shows branch behavior, not absence of the bug.
9. Request an independent correctness review for code that enforces a security or data-integrity invariant, including an atomic eligibility guard, even when the fix preserves it, through [skill://requesting-code-review](skill://requesting-code-review). If a required review cannot run, report it and do not call the fix ready to merge.
10. Watching a test fail before the fix does not require a separate failing-test commit. Add one only when commits are authorized and the active Git and check policy allows it ([sequence verifiable units](principles/sequence-verifiable-units.md)).
11. Close with [skill://verification-before-completion](skill://verification-before-completion).

## Focused fix

Skip the design step in 5, even across a function boundary, only when all of these hold and you record the evidence for each:

- Runtime evidence places the cause in one subsystem.
- Interfaces and state semantics are unchanged: no signature, ownership, schema, migration, security, concurrency, transaction, deployment, or routing change. Security includes authentication, authorization, cryptography, and secret handling.
- A cheap regression check exercises the failure under the relevant runtime settings, and you can verify it where the user saw it.
- Competing designs and contradictory evidence are ruled out.

Patch size alone never qualifies. If later evidence breaks a condition, return to the full procedure. Active skill gates still apply.

## Conditions

- Cannot reproduce after real effort: report what was tried and the evidence gathered. Describe the instrumentation that would settle it. Do not merge or release a speculative fix.
- For a process that exits or hangs, see [process handling](references/process-handling.md). For crash or incident evidence without a live system, use [trace forensics](trace-forensics.md) or [runtime forensics](runtime-forensics.md).
- Fix an adjacent defect only when the requested fix depends on it. Leave other defects out of the change and the report.

## Completion evidence

- What broke, the root cause, the fix, and the decisive failing and passing output. Trim that output and remove credentials and customer data.
- For a task that includes publication or deployment, report:
  - what was published
  - the version and behavior the affected runtime served, through the authenticated path when relevant
  - any blocker with its next action

  Missing or contradictory runtime evidence leaves the incident open even after a successful publish.

## Permissions

A fix request authorizes in-scope edits and local verification. Commits follow [skill://conventional-commits](skill://conventional-commits). Push, PR, deploy, and production access each need their own authority ([opening a PR](opening-a-pr.md)).
