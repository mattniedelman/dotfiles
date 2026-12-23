# Outcome-oriented execution

Use during an authorized rewrite or migration with explicit phase boundaries. Converge on the intended, verifiable end state instead of keeping every intermediate step smooth. Temporary compatibility code often becomes long-lived debt. See the [library contract](../contract.md).

## Guidance

- Put end-state integrity ahead of stability during the transition.
- Intermediate breakage is acceptable when it is planned, scoped, and reversible, and stays off shared branches and live systems.

## Procedure

1. Confirm that the work is a planned rewrite or migration and list its phase boundaries.
2. Declare where temporary breakage is acceptable.
3. Keep high-signal checks running for the areas you are actively touching.
4. At plan completion, run the static and runtime verification for the changed code under the active check policy. Report anything left unexercised.

An intermediate state never counts as done. External compatibility commitments still hold.

## Related

- [Migrate callers, then delete legacy APIs](migrate-callers-then-delete-legacy-apis.md) and [sequence verifiable units](sequence-verifiable-units.md)
- skill://writing-plans and [evidence](../references/evidence.md)
