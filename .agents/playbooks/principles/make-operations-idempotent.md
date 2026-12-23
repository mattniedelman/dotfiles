# Make operations idempotent

Use when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Every state-changing operation should converge to the correct state however many times it runs and wherever the previous run stopped. See the [library contract](../contract.md).

## Procedure

1. Read the current state, compare it with the goal, and apply only the difference. Derive each step from what exists instead of what the previous run meant to do.
2. Make leftovers recognizable as stale: locks, temporary files, half-written records, and claimed jobs. The evidence of staleness must hold wherever the previous run could have stopped.
3. Write to a temporary path and rename it into place.
4. Ask what happens if the operation runs twice, and what happens after a crash at every possible point.
5. If the answer depends on what was left behind, add a reconciliation step.

Checking these cases doesn't authorize running a destructive or externally visible operation. Use a safe target or a scaled probe.

## Related

- [Separate before serializing shared state](separate-before-serializing-shared-state.md)
- [process handling](../references/process-handling.md) for stale processes and unexpected exits
