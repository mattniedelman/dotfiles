# Explain the number

Use before measuring, and before trusting, reporting, or acting on a measured speedup, regression, throughput, latency, or eval result. See the [library contract](../contract.md) and [evidence](../references/evidence.md).

## Procedure

1. Before running, write down the decision the measurement informs, the result that would change it, and the noise floor.
2. Stop when the run-to-run spread is larger than the effect, and report the result as inconclusive.
3. Ask why the result isn't double. Identify the limiting resource or code path from a profile, or from counters taken during a run. A guess from reading code doesn't identify the limiter.
4. List what else the number could be measuring, and rule out each with evidence:
   - errors
   - skipped or cached work
   - code that never ran
   - an untuned side of the comparison
   - noise
   - a part too small to matter
5. Keep the run count, spread, and limiter next to the number wherever it appears.

## Eval results

Ask whether every run did the task, whether the gap persists across trials and models, and whether the scenario matters. Answer from existing runs where possible. New model runs or paid campaigns need their own approval; otherwise state what remains untested.

## Scale

A reported slow case is an accepted baseline. Use a relevant scaled-down probe instead of reproducing the full slow run.

## Related

- [Prove it works](prove-it-works.md)
- [comparisons](../references/comparisons.md)
