# Prototype

Use when the user asks for a throwaway artifact to decide a question of layout, interaction, density, behavior, timing, or approach. The deliverable is the decision. The production build follows [feature](feature.md). A request for an opinion or comparison alone does not authorize building one; see [read-only review](read-only-review.md) or [investigation](investigation.md).

Read [the contract](contract.md), [preparation](references/preparation.md), and [comparisons](references/comparisons.md).

## Inputs

- The decision the prototype must settle, stated in one sentence.
- Known constraints, references, and the scratch location.
- Any limit on dependencies, network use, or spend.

## Procedure

1. Scope the decision. Without one there is no prototype; route the work to feature.
2. Follow [skill://brainstorming](skill://brainstorming) and honor its gates. An agreed decision and design satisfy the matching steps.
3. When the design space is open, gather prior art and reference material: themes, palettes, layouts, comparable products. Summarize them and let the user pick directions before building. Skip this when the direction is set.
4. Build in an isolated scratch directory, apart from production source. Use the lightest stack that shows the idea: plain HTML, CSS, and JavaScript with a local server for visual questions, or the smallest script that exercises a behavior or timing question. Skip production frameworks and abstractions. Secrets, data handling, and permissions still matter even though code polish does not.
5. Offer variations the user did not ask for when they change the decision, and discard an approach that fails ([exhaust the design space](principles/exhaust-the-design-space.md)). The count of variants follows the question, not a quota, and never justifies spend.
6. Put alternatives behind one switcher (buttons or a keypress) with a visible label on each. The user can then compare them in place.
7. Observe each variant where the user would see it. Screenshot and drive visual variants with [skill://visual-exploration](skill://visual-exploration); for behavior or timing, print the output, log the measurement, or watch the render. The observation is the evidence; assertions are optional.
8. Judge the variants against the user's experience ([experience first](principles/experience-first.md)) and recommend one, with trade-offs and what remains unknown.
9. Hand the chosen direction to [feature](feature.md), starting from the design gate. Do not copy prototype code into production by default.

## Conditions

- A variant needs a dependency, service, or paid call: ask first.
- The question turns out to be a performance claim: measure through [perf issue](perf-issue.md).
- A long-running preview server follows [process handling](references/process-handling.md).
- Skipped checks and tests are expected for throwaway code; name them so nobody mistakes the artifact for verified software.

## Completion evidence

- The variants explored and observed evidence. Use screenshots for visual choices. Record output or timing for behavior.
- Trade-offs, a recommendation, the scratch path, and a plain statement that the artifact is throwaway.
- The decision recorded in the tracking item or design record before any scratch deletion ([tracking](references/tracking.md)).

## Permissions

The request covers scratch files and local previews. It does not authorize production edits, publication, or spend. Delete scratch content only after the decision is recorded and the user no longer needs it.
