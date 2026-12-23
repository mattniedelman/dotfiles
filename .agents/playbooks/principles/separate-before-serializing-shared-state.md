# Separate before serializing shared state

Use when concurrent actors might write the same file, branch, key, or state object. Remove the sharing first, and serialize only when one shared writer is a real invariant. See the [library contract](../contract.md).

## Procedure

1. Ask whether the actors need one shared object or are publishing independent facts.
2. By default, give each actor its own file, key, branch, or state directory, and merge only where the state is read. Workers that each write a separate field into one `state.json` still share mutable state.
3. When one shared write target is a real invariant, serialize access with a mechanism such as a lockfile or compare-and-swap. One writer or sequential phases also work.

Instructions are not concurrency control. Treat the urge to add a lock as a smell and check whether separation removes the need.

## Related

- skill://using-git-worktrees for separate checkouts
- [Make operations idempotent](make-operations-idempotent.md)
