# Migrate callers, then delete legacy APIs

Use when introducing a new internal API while old callers still exist. Migrate the callers and delete the old API in the same wave instead of keeping a compatibility layer. See the [library contract](../contract.md).

## Conditions

Apply this only when all of these hold:

- External users do not depend on backward compatibility.
- The project can accept a coordinated breaking change.
- The new API is part of a simplification or refactoring effort.

If one fails, keep compatibility and raise the migration path with the user.

## Procedure

1. Find every caller with language-aware references, then text search for config, docs, and uses resolved at run time.
2. Confirm the conditions, including callers outside this repository.
3. Migrate every caller within the authorized scope.
4. Update tests to assert the new contract. Delete tests that only protected details of the old design, and keep tests of behavior that remains supported.
5. Delete the old API, its aliases, and comments that describe it.
6. Verify the affected callers; see [evidence](../references/evidence.md).

## Related

- [Outcome-oriented execution](outcome-oriented-execution.md) and [test behavior](test-behavior-not-implementation.md)
