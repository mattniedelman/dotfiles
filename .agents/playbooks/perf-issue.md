# Perf issue

Use for a request to diagnose or fix a specific speed, memory, or resource complaint. A request to explain the slowness stops at the diagnosis. Repeated improvement of one metric toward a target is [hillclimb](hillclimb.md). Wrong behavior at normal speed is [bug fix](bug-fix.md).

Read [the contract](contract.md), [preparation](references/preparation.md), and [evidence](references/evidence.md).

## Inputs

- The complaint, the affected operation, and the workload where it appears: data size, history, state, concurrency.
- The target or acceptable value, if the user has one.
- The active check policy.

## Procedure

1. Accept the reported slow case as the baseline. Do not spend the full slow run again just to confirm it. Choose a scaled or targeted probe that exercises the same path and still shows the symptom; say how it relates to the reported case.
2. Capture a baseline where the user sees the slowness, with a profiler, trace, or timed command. Before trusting any number, check:
   - The measured work is the work the user waits for, and errors are counted.
   - Warm and cold state, caches, and input size are stated.
   - Enough samples exist to see the noise: report median and spread.
3. Trace the code and profile to ground each hypothesis. Do not claim a ceiling or a cost from reading source alone ([explain the number](principles/explain-the-number.md), [attack the premise](principles/attack-the-premise.md)). Follow [skill://systematic-debugging](skill://systematic-debugging) when the cause is unclear; add timing or counters with [skill://observability](skill://observability) practices where visibility is missing.
4. Try remedies in this order, cheapest first, and stop as soon as the target is met:
   - Don't do it: stop producing work nothing uses.
   - Do it once: cache or reuse the result.
   - Do it less: use smaller inputs or fewer calls, or a better algorithm.
   - Do it later.
   - Do it when nobody is waiting.
   - Do it concurrently.
   - Do it cheaper.
5. Settle design before code when the fix crosses a function boundary or changes caching, consistency, ordering, or resource limits: [skill://brainstorming](skill://brainstorming).
6. Apply one change and measure it, then keep or revert it before starting another ([sequence verifiable units](principles/sequence-verifiable-units.md)). A change that does not move the metric past noise comes out, even if it looks faster in the source ([laziness protocol](principles/laziness-protocol.md)).
7. Confirm behavior is unchanged with the relevant checks ([prove it works](principles/prove-it-works.md)). Faster with fewer results or swallowed errors is a regression.
8. Compare baseline and final artifacts with the same method and conditions. Results that are inconclusive or measured on a different target are not a pass.
9. Close with [skill://verification-before-completion](skill://verification-before-completion). Request review through [skill://requesting-code-review](skill://requesting-code-review) when the change touches concurrency or data integrity.

## Conditions

- The probe cannot reproduce the symptom: fix the workload before changing code.
- The bottleneck lies in a dependency, network, or external service: report the evidence and the options.
- Long profiling runs follow [process handling](references/process-handling.md). Delayed metrics or logs need their documented delivery time before you treat their absence as a finding.
- Paid load tests, production traffic, or shared environments need explicit permission.

## Completion evidence

- Baseline, final value, delta, sample count and spread, workload, and artifact paths.
- The mechanism that explains the change, the checks that preserve behavior, and limits of the probe.
- If a PR is requested, cite the measurement there ([opening a PR](opening-a-pr.md)).

## Permissions

A fix request authorizes local profiling, temporary instrumentation, and in-scope edits. Remove temporary instrumentation unless the user wants it kept.
