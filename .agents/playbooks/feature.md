# Feature

Use for an explicit request to add or extend behavior. A question about how a feature could work is discussion, and discussion is read-only. Correcting existing behavior is [bug fix](bug-fix.md); changing structure alone is [refactoring](refactoring.md); an open design question that only a throwaway artifact can answer is [prototype](prototype.md).

Read [the contract](contract.md) and [preparation](references/preparation.md) first.

## Inputs

- The requested behavior and what the user can observe when it works.
- The target repository, branch base, and active check policy.
- The authoring, style, and lint owners for every file type you expect to touch.
- Any existing spec, plan, or tracking item. Reuse it.

## Procedure

1. Trace the affected subsystem: entry points, data flow, callers, state owners, and the existing convention for similar behavior. Read the code; do not design from the request text alone. See the principle on [choosing data structures first](principles/foundational-thinking.md).
2. Settle the design through [skill://brainstorming](skill://brainstorming) and honor its approval gate. An approved design or spec already in hand satisfies the step. Record an ADR with [skill://adr](skill://adr) for a one-way decision such as a schema, interface, or dependency direction.
3. Choose the data structures before writing logic; see [model the domain](principles/model-the-domain.md), [type system discipline](principles/type-system-discipline.md), and [boundary discipline](principles/boundary-discipline.md). Prefer:
   - a state machine to scattered booleans
   - a table or registry to branching
   - a typed model to repeated assumptions about data
4. Decide what runs in what order before dispatching parallel work. Write one line each for:
   - Blocking first steps: checks and approvals that precede parallel work.
   - Independent workstreams: disjoint files, services, or layers can run in parallel.
   - Shared mutable state: split the target first ([separate before serializing](principles/separate-before-serializing-shared-state.md)) and serialize only for a real invariant.
   - Smallest safe decomposition: if one worker is best, say why.

   Mark a line that does not apply `n/a` with the reason, and keep it.
5. Plan multi-step work with [skill://writing-plans](skill://writing-plans), then execute it with [skill://subagent-driven-development](skill://subagent-driven-development) or [skill://executing-plans](skill://executing-plans), whichever the user chose. Use [skill://using-git-worktrees](skill://using-git-worktrees) to isolate concurrent writers. A delegate gets file paths, the chosen data structures, success criteria, the preparation sources, and an exclusive branch or worktree. Code-coupled work goes to one owner; split off only slices that produce independent artifacts.
6. Build in small units and verify each before starting the next ([sequence verifiable units](principles/sequence-verifiable-units.md)). Apply [skill://test-driven-development](skill://test-driven-development) where its trigger holds. Delete what the change makes obsolete and migrate every caller of a changed interface ([migrate callers](principles/migrate-callers-then-delete-legacy-apis.md)). Keep supported compatibility commitments.
7. Exercise the behavior the way the user meets it. Run the changed command or call the endpoint. Load a changed page in a browser. For UI work use [skill://visual-exploration](skill://visual-exploration) and [skill://impeccable](skill://impeccable). See [evidence](references/evidence.md) and [prove it works](principles/prove-it-works.md).
8. Get review through [skill://requesting-code-review](skill://requesting-code-review). Handle findings with [skill://receiving-code-review](skill://receiving-code-review).
9. Close with [skill://verification-before-completion](skill://verification-before-completion), after the final edit.

## Conditions

- Several valid code shapes exist and the choice is costly to reverse: present them to the user with trade-offs, or run a small [prototype](prototype.md). Do not pick silently.
- Scope grows past the approved design: stop and re-agree the design.
- Fix a nearby bug or cleanup only when the requested behavior depends on it. Leave other adjacent problems out of the change and the report.
- Long build or service waits follow [process handling](references/process-handling.md).

## Completion evidence

- The requested behavior observed through the real interface. Include the command or action and its output.
- Required tests and checks under the active policy, run after the last edit, with anything unexercised named.
- Design decisions taken, decisions still open, and tracking updated per [tracking](references/tracking.md).

## Permissions

The request authorizes in-scope code changes and their prerequisites. Commits follow [skill://conventional-commits](skill://conventional-commits) and [skill://git-workflow](skill://git-workflow). A pull request, publication, deployment, or spend each needs its own authority; when the user asks for a PR, use [opening a PR](opening-a-pr.md).
