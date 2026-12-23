# Subtract before you add

Use when ordering an addition, refactoring, or rewrite. Remove complexity first, then build on the simpler base. Aim to leave the design slightly simpler and more capable behind the same or a smaller interface. See the [library contract](../contract.md).

## Guidance

- Remove dead code, redundant validators, and stub references before constructing anything.
- Cut to the minimum before investing in polish.
- Design for observed usage instead of speculative edge cases.
- Do not add speculative validators, parsers, or guards beyond what the specification demands.
- Simplify prompts by removing redundant instructions and excess templates.
- Delete a reference with no novel content instead of leaving a stub.

## Limits

Confirm that code is dead by checking its references and any use resolved at run time. Keep supported behavior, compatibility commitments, and tests that still protect behavior. Removal outside the authorized scope, including user-authored instructions or skills, is a proposal.

## Related

- [Laziness protocol](laziness-protocol.md) and [migrate callers, then delete legacy APIs](migrate-callers-then-delete-legacy-apis.md)
