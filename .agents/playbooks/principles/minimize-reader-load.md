# Reduce reader load

Use when reviewing or shaping code that is hard to trace. Reader load is the work needed to understand code. It grows along independent axes: layers to trace between a question and its answer, and hidden or mutable state to hold in mind. See the [library contract](../contract.md).

## Guidance

- Collapse layers that only forward, and inline them:
  - wrappers with one caller
  - adapters that lack a second use
  - pass-through methods
- Shrink the scope of state:
  - return values over mutation
  - locals over fields
  - fields over module state
  - module state over globals
- Derive values instead of keeping copies in sync.
- State each invariant once at the boundary instead of in every consumer.

## Check

Ask whether a new reader can quickly answer where X comes from and what can change it. Half a minute is a useful rough target. If the reader can't, cut layers or state.

A review reports these findings without editing. Keep a layer that enforces a real boundary or provides a supported interface.

## Related

- [Boundary discipline](boundary-discipline.md) and [laziness protocol](laziness-protocol.md)
