# Redesign from first principles

Use when integrating a new requirement into an existing design. Shape the design as if the requirement had been a core assumption from the start. This preserves future options. See the [library contract](../contract.md).

## Procedure

1. Read all affected files and understand the current design.
2. Ask what you would build if you were writing it from scratch with this requirement.
3. Compare that answer with the current design. When it calls for a redesign beyond the request, present it as a proposal with its cost and wait for approval.
4. For an approved redesign, plan the whole change and deliver it in increments.
5. Propagate the change through every reference: types, docs, examples, and rationale.

Supported behavior and compatibility commitments apply to the new design.

## Related

- skill://brainstorming and skill://adr for hard-to-reverse decisions
- [Foundational thinking](foundational-thinking.md) and [sequence verifiable units](sequence-verifiable-units.md)
