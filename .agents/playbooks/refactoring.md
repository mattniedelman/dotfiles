# Refactoring

Use for an explicit request to change structure while behavior stays the same. Added behavior is [feature](feature.md). Corrected behavior is [bug fix](bug-fix.md). A large or cross-cutting restructuring belongs in [multi-phase plan](multi-phase-plan.md). A request to assess code quality is [read-only review](read-only-review.md).

Read [the contract](contract.md) and [preparation](references/preparation.md).

## Inputs

- The structural problem the user wants solved and the files in scope.
- The public interfaces, outputs, side effects, error behavior, and supported compatibility promises that make up the behavior contract.
- The active test and check policy.

## Procedure

1. Trace the affected subsystem and write down the contract it keeps.
2. Before moving anything, choose the cheapest way to hold that contract that would still catch a behavior change:
   - existing tests
   - a recorded baseline or snapshot
   - a characterization test
   - an old-versus-new output comparison

   Type check and lint alone do not hold a contract. New tests are not required for a prose-only or trivially mechanical change; follow the active check policy. See [evidence](references/evidence.md).
3. State which structure the code is missing ([model the domain](principles/model-the-domain.md)). Keep plain code when it is already clear and local. A restructuring should delete branches or invalid states. One that only adds indirection does not qualify.
4. State the target module layout, types, and call graph as if built today ([data structures first](principles/foundational-thinking.md), [first principles redesign](principles/redesign-from-first-principles.md)). This is a proposal: a redesign beyond the request needs approval. Settle a design that crosses function boundaries with [skill://brainstorming](skill://brainstorming), then plan with [skill://writing-plans](skill://writing-plans).
5. Delete before adding: dead code, one-caller wrappers, redundant validators, orphan references ([subtract before you add](principles/subtract-before-you-add.md), [laziness protocol](principles/laziness-protocol.md)). Check that a guard or shim protects no supported behavior before removing it. Drop speculative cleanup.
6. Move in small behavior-preserving steps and check the contract after each ([sequence verifiable units](principles/sequence-verifiable-units.md)). For an API reshape, use `lsp` references to migrate every caller and delete the old API in the same change ([migrate callers](principles/migrate-callers-then-delete-legacy-apis.md)). No parallel old and new paths, except where an external compatibility commitment requires one. Search strings, config, docs, and prose for renamed names that the language server misses.
7. Delegate mechanical edits only with exact paths, the names being moved, the behavior to hold, and an exclusive worktree ([skill://using-git-worktrees](skill://using-git-worktrees)). Review the diff yourself.
8. Prove equivalence on the real artifact ([prove it works](principles/prove-it-works.md)) by diffing old and new outputs or replaying the baseline. Where neither applies, exercise the changed interface directly. Compile success is not proof.
9. Check that the change made the code easier to follow, with less for a reader to track ([reader load](principles/minimize-reader-load.md)). If nothing got easier, revert and say so.
10. Order commits as subtraction, then reshape, then follow-on cleanup, using [skill://conventional-commits](skill://conventional-commits). Close with [skill://verification-before-completion](skill://verification-before-completion) and, for review, [skill://requesting-code-review](skill://requesting-code-review).

## Conditions

- The cleanup exposes a real bug or missing feature: report it and keep the refactor on the pinned behavior. Fix it separately only with authority.
- The contract is unknown or untestable: record what is pinned and what is not, and tell the user before moving risky code.
- Generated or vendored files: change the source and regenerate.
- Treat any behavior difference as a defect in the refactor. Fix or revert it; never re-pin the baseline to match.

## Completion evidence

- The structure that changed and the contract you checked it against.
- The equivalence result after the final edit. State the method and its limits.
- What was deleted, what stayed, what was reverted, and why the result is easier to read. No new behavior.

## Permissions

The request authorizes the requested structural change and caller migration. Widening into redesign, publishing, or merging needs separate authority ([opening a PR](opening-a-pr.md)).
