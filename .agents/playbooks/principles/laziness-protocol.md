# Laziness protocol

Use when refactoring, judging the size of a diff, or considering a new abstraction, layer, or threaded signal. Favor deletion and the smallest change that solves the problem. See the [library contract](../contract.md).

## Guidance

- Consolidate decisions. Don't repeat a choice in several places. Put it behind one source of truth and pass the result on as a simple value or flag.
- Make the smallest change that solves the problem. Fewer lines beat tidy-looking boilerplate.
- Prefer removing code to adding it, within the authorized scope.

The smallest diff must still solve the cause. A patch over the symptom doesn't qualify; see [fix root causes](fix-root-causes.md). Keep supported behavior and compatibility commitments while deleting.

## Related

- [Subtract before you add](subtract-before-you-add.md) and [reduce reader load](minimize-reader-load.md)
