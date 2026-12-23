# Multi-phase plan

Write a checklist that an owner can run box by box and the user can audit from evidence. The plan is the deliverable. Do not build it.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md), [tracking](references/tracking.md), [comparisons](references/comparisons.md). Load a principle when it applies:

- [Sequence verifiable units](principles/sequence-verifiable-units.md)
- [Foundational thinking](principles/foundational-thinking.md)
- [Laziness protocol](principles/laziness-protocol.md)
- [Separate before serializing shared state](principles/separate-before-serializing-shared-state.md)
- [Prove it works](principles/prove-it-works.md)

## Trigger

The user asks to plan work that needs several phases or several pull requests. When the change touches a file or two and the approach is obvious, say a plan is not needed and stop.

## Prepare

1. Resolve the goal, constraints, and acceptance criteria. Reuse an approved design if one exists.
2. Run `skill://brainstorming` when its trigger applies, and follow `skill://writing-plans` for the plan format and its gates. Save a plan file only under the condition in Permissions. The requirements below add to that method and do not create a second artifact.
3. Read the affected code and identify the owners of shared files, interfaces, and state.

## Steps

1. List open questions. Answer what source and documentation can answer. Ask the user about product or preference calls that no run can settle.
2. If only a run can settle a question, propose a [prototype](prototype.md) and run it after the user authorizes it.
3. Open the plan with what changes, the phase or PR identifiers in landing order, and the dependency graph. State which units are independent, which wait for which, and the files each may touch.
4. Give each unit its own section with one change and its own evidence. Add checkboxes for:
   - Dependencies.
   - Files to edit.
   - The change to build.
   - The observable result.
   - Verification.
5. Make verification match the change. Cover automated tests where behavior needs them, a live scenario through the real interface with a pass condition, and, for performance claims, the metric, probe, baseline measured first, and failing threshold. Record why a kind of check does not apply.
6. Mark units that change an interaction for user review before integration.
7. Note what stays unproven and the risk of each open item.
8. Link a tracker entry per [tracking](references/tracking.md) if the repository already uses Beads.

## Conditions

- When units need the same file or shared state, separate the ownership, or order them and say so.
- When the user corrects a requirement, revise the affected units and their dependents together.
- A unit cannot be verified on its own: merge it with the unit that makes it observable, or add a way to observe it.
- Execution is requested: after explicit approval, use `skill://executing-plans` or `skill://subagent-driven-development` as they apply.

## Done when

The plan is in the reply, or in a file when a written file was requested or authorized. Every unit has checkboxes and a verification path. The reply gives the unit identifiers with dependencies, the units held for review, what remains unproven, and the file path if a file was written. Stop after sending that reply.

## Permissions

A planning request is read-only. Deliver the plan in the reply. Write a plan file only when the user explicitly asks for a written file or authorizes saving one. Each of these also needs a separate explicit go:

- creating branches or pull requests
- running prototypes
- starting execution

Landing order in a plan does not grant merge authority.
