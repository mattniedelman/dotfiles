# Principle index

Load a principle when its trigger matches the work in front of you. There is no requirement to read them all or to recite their names. A principle informs decisions but does not grant authority; see the [library contract](../contract.md).

## Design and scope

- [Laziness protocol](laziness-protocol.md): refactoring, sizing a diff, or considering new layers
- [Foundational thinking](foundational-thinking.md): data structure choices and scaffold order, or shared state
- [Redesign from first principles](redesign-from-first-principles.md): adding a new requirement to an existing design
- [Subtract before you add](subtract-before-you-add.md): ordering an addition, refactoring, or rewrite
- [Reduce reader load](minimize-reader-load.md): code that is hard to trace
- [Outcome-oriented execution](outcome-oriented-execution.md): planned rewrites and migrations with phases
- [Experience first](experience-first.md): product, UX, or feature-scope trade-offs
- [Exhaust the design space](exhaust-the-design-space.md): a novel interaction or architecture choice
- [Build the lever](build-the-lever.md): non-trivial work that a tool can do or prove

## Architecture

- [Model the domain](model-the-domain.md): stateful or heavily branching logic
- [Boundary discipline](boundary-discipline.md): validation, error handling, and adapters
- [Type system discipline](type-system-discipline.md): types and signatures
- [Make operations idempotent](make-operations-idempotent.md): steps that face crashes and retries
- [Migrate callers, then delete legacy APIs](migrate-callers-then-delete-legacy-apis.md): replacing an internal API
- [Separate before serializing shared state](separate-before-serializing-shared-state.md): concurrent writers

## Verification

- [Fix root causes](fix-root-causes.md): debugging
- [Attack the premise](attack-the-premise.md): repeated fixes failing on a shared assumption
- [Prove it works](prove-it-works.md): before declaring work done
- [Sequence work into verifiable units](sequence-verifiable-units.md): multi-step work and commit order
- [Test behavior and leave internals free](test-behavior-not-implementation.md): writing or keeping tests
- [Explain the number](explain-the-number.md): measurements and eval results

## Collaboration and maintenance

- [Guard the context window](guard-the-context-window.md): large outputs and delegated work
- [Never block on the human](never-block-on-the-human.md): reversible work already authorized
- [Encode lessons in structure](encode-lessons-in-structure.md): a recurring correction
