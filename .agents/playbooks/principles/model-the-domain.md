# Model the domain

Use when writing stateful logic, or when code branches heavily or repeats the same structural assumption across files. Encode the domain in a data structure instead of scattering it across conditionals. The right structure makes invalid states impossible to represent and removes branches. See the [library contract](../contract.md).

## Choose a structure

- A state machine for scattered booleans or phase checks
- A typed model for loose parameters
- A map, registry, or discriminated union for branching spread across files
- A reducer for ad hoc mutations
- An index, queue, or normalized collection where the access pattern calls for it

## Limits

Don't force it. Keep plain code when the structure is clear, local, and unlikely to grow. Distrust an abstraction that adds indirection without removing branches or invalid states.

Warning signs: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.

## Related

- [Foundational thinking](foundational-thinking.md) and [type system discipline](type-system-discipline.md)
- skill://domain-model-context when the repository has a domain model
