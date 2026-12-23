# Type system discipline

Use when designing types or reviewing function signatures, and when writing code in a statically typed language. Make the compiler reject impossible states, mismatched primitives, and unhandled variants. See the [library contract](../contract.md).

## Guidance

- Make illegal states unrepresentable.
- Give semantic primitives their own types. When two arguments share a primitive type but mean different things, type them separately and validate once at creation.
- Treat external data as untyped until parsed. JSON, RPC payloads, command-line arguments, config, environment variables, and database rows pass through a parse function at the boundary that returns the typed model.
- Handle every variant exhaustively so that adding one makes the compiler report each place to update.
- Derive types from the authoritative schema instead of writing a parallel one by hand.

Follow the language and project conventions, and keep type changes within the requested scope.

## Related

- [Boundary discipline](boundary-discipline.md) and [model the domain](model-the-domain.md)
