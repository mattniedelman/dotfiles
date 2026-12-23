# Documentation

Write or revise documentation whose claims match the current system.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md). Load a principle when it applies:

- [Reduce reader load](principles/minimize-reader-load.md)
- [Subtract before you add](principles/subtract-before-you-add.md)
- [Experience first](principles/experience-first.md)
- [Prove it works](principles/prove-it-works.md)

## Trigger

The request is to draft, restructure, or substantively edit a page, or to update docs for a behavior change. A review of finished prose without edits goes to [read-only review](read-only-review.md).

## Prepare

Complete this before drafting, and give delegates the same sources:

1. Identify the reader, what they need to do, and the owning page.
2. Load `skill://tech-writer` and `skill://writing-whip`. Read the tech-writer reference for the page's mode and its anti-patterns. Where that skill cites another project's conventions, use this repository's.
3. Find the style and lint owners:
   - repository instructions and documentation conventions
   - the project `.vale.ini`
   - the user-level Vale configuration under it
4. Determine which Vale sections match each target path, then read the definitions of the applicable rules. Fix what each rule intends. A suppression needs a stated reason and a mention in the report.
5. Collect the evidence for each claim: source, schema, command help, generated reference, or an observed run. An approved plan describes intent, not behavior.

## Steps

1. Pick a primary mode for the page: tutorial, how-to, reference, or explanation.
2. Read sibling pages so the new text matches them.
3. Outline by real use. Lead with what most readers came for.
4. Update the owning page. Replace outdated and duplicate text instead of appending. Do not add change history.
5. Use real values for fixed items and clear placeholders for reader-supplied ones.
6. Run documented commands and examples where they are safe and in scope. Mark the rest unverified in the report.
7. After the final edit, run Vale on the changed files and the repository's documentation build or link check.

## Conditions

- Source and existing docs disagree: document current behavior and report the discrepancy. Do not change code to match the text.
- A generated page needs a fix: change its source.
- A claim cannot be verified: remove it, or label it and tell the user.
- A file type Vale cannot parse: check the prose against the rules by reading it and say so.
- A new page is needed: add its navigation entry and inbound links.

## Done when

All of these hold:

- the requested pages exist
- claims are tied to evidence
- links resolve
- Vale ran on the final text and the results are reported
- unexercised examples are listed

Prose changes do not need new tests.

## Permissions

Edits cover the requested documentation. An approved draft is required for site publishing, release notes, PR text, and messages to anyone. Commits follow the task's authorization.
