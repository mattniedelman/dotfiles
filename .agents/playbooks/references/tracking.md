# Tracking

Use in a repository that already uses Beads, when delegating work that has a
task record, and before deleting scratch artifacts.
[The shared contract](../contract.md) applies.

Do not initialize Beads in a repository that lacks it. Do not create an issue for
every tiny action. Load `skill://beads-workflow` for Beads work.

## Keep the task record

1. Use the task's Bead as the durable record.
2. Put scope and constraints in its description, and observable completion
   conditions in its acceptance criteria.
3. Link or append decisions and evidence.
4. Keep ownership, status, and real dependencies accurate.
5. Record verification and remaining work before closing.

## Keep other artifacts in their place

- Assignments, required plans, and generated briefs are execution views. Each
  references the Bead instead of becoming a second record.
- Notebooks and ledgers keep runtime state.
- Preserve durable decisions in or through the Bead before deleting a scratch
  artifact. Without Beads, keep them wherever the task or repository already
  records decisions.
- Keep Bead IDs out of branch names and commit messages.

## Related principles

- [Guard the context window](../principles/guard-the-context-window.md)
- [Sequence verifiable units](../principles/sequence-verifiable-units.md) when
  splitting work into items with their own completion evidence
