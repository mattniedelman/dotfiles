# Test behavior and leave internals free

Use when writing, changing, or keeping a test. A test is a claim about what users of the code can observe through its interface: return values, errors, readable state, and effects on outside systems. Private helpers, internal call order, and intermediate data are internals. See the [library contract](../contract.md).

## Judge each test

Imagine two edits:

- Break the behavior with a wrong value, or with a skipped or doubled effect. A test that still passes is not proof. Common causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- Change the internals while keeping every observable result. A test that now fails is pinned to the internals.

Keep a test that catches the first edit and passes after the second. Rewrite or delete the rest within the authorized scope.

## Write the test

- Drive the code through its public interface with a concrete input.
- Derive the expected value from the requirement.
- Count what an external service receives as behavior. A call to an internal helper isn't behavior.
- Pair "this never happens" with a case where it does happen.
- Assert the error type that callers branch on instead of the message.
- Pin a constant only when the value is a promise to users, such as a documented default, and name that promise.

This doesn't require new tests for every prose or refactoring change.

## Related

- skill://test-driven-development
- [evidence](../references/evidence.md)
