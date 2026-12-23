# Foundational thinking

Use before writing logic. It covers core type choices, the order of scaffold and feature work, and state that concurrent actors share. See the [library contract](../contract.md).

## Guidance

- Get the data structures right before writing logic. Define core types early.
- Trace every access pattern and choose structures that match the dominant paths.
- Apply "don't repeat yourself" to the structure, and leave incidentally similar lines alone.
- Before sharing state between actors, ask what happens if another actor modifies it concurrently. If anything would change, isolate it. See [separate before serializing shared state](separate-before-serializing-shared-state.md).
- Scaffold first. Work that helps every later phase, such as CI, tests, and shared types, goes first, after removing dead code.
- Make small, single-purpose commits within the task's commit authority.

Scaffolding stays proportional to the task. New CI or test infrastructure outside the requested change is a proposal.

## Related

- [Model the domain](model-the-domain.md), [subtract before you add](subtract-before-you-add.md), and [sequence verifiable units](sequence-verifiable-units.md)
- skill://writing-plans for multi-step work
