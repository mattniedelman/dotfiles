# Sequence work into verifiable units

Use for multi-step work such as sweeps, migrations, or runs of similar edits, and when ordering commits or pull requests. Break the work into small units that each end in a state you can check. See the [library contract](../contract.md).

## Procedure

1. For each unit, start from a known-good state, make one change, run its check, and proceed only when it passes.
2. Run the check for each unit even when a tool makes the edits.
3. Order delivery so a reviewer can follow the proof, such as:
   - the failing test, then the fix
   - the removal, then the reshape
   - the baseline, then the treatment

   Separate commits for these are optional and follow the active Git and check policy.
4. Make each commit complete and checkable on its own.

Choose cheap checks that cover the unit under the active check policy. When agents edit concurrently, run checks at the agreed boundary instead of during their writes. Commits and pull requests follow the task's authority and draft approval.

## Related

- skill://test-driven-development, skill://executing-plans, and skill://conventional-commits
- [Build the lever](build-the-lever.md) and [evidence](../references/evidence.md)
