# Attack the premise

Use when two or more fixes that share one assumption have failed the same check. Suspect the assumption before the individual fixes. Authority comes from the [library contract](../contract.md).

## Procedure

1. Write the premise down as one sentence that every failed fix assumed.
2. Choose an observation that would come out differently if the premise were false, and make it before writing another fix. A diagnosis request is read-only.
3. Study how the failures are distributed as well as how large they are. Which inputs, hosts, components, or runs fail, and which never do?
4. If the evidence contradicts the premise, find what the failures share that the premise did not predict.
5. If one part is always on the losing side, change what puts it there. Don't add a mechanism that cleans up after it.

Don't start the next fix until the premise is written and tested. If it can't be tested with available access, say so and describe the observation that would settle it.

## Related

- skill://systematic-debugging for any bug or unexpected behavior
- [Fix root causes](fix-root-causes.md) and [explain the number](explain-the-number.md)
- [evidence](../references/evidence.md)
