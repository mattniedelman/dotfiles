# Boundary discipline

Use when wiring validation, error handling, or framework adapters. Apply it to the code already in scope; see the [library contract](../contract.md).

## Guidance

- Validate, narrow types, and handle errors where data crosses a system boundary: command-line arguments, config files, environment variables, external APIs, and the network.
- Inside the boundary, trust the types. Don't re-validate or add redundant null checks.
- Parse raw data into domain types at the boundary.
- Keep transport and framework types out of the public surface.
- Put business logic in framework-free pure functions. Keep the shell that calls them thin.

## Tests to apply

1. Is this data crossing a boundary right now? If not, the validation is redundant.
2. Can this be a pure function that the shell calls? If yes, extract it when the change already touches that logic.

Before removing an existing guard, confirm that no supported caller can still send the state it handles. A guard that protects a real boundary or a compatibility commitment stays.

## Related

- [Type system discipline](type-system-discipline.md)
- [Fix root causes](fix-root-causes.md)
