# Encode lessons in structure

Use when you are about to write the same instruction a second time or notice a recurring correction. See the [library contract](../contract.md).

## Procedure

1. Describe the recurring failure and point to the occurrences.
2. Look for a mechanism that enforces the rule, checking for an existing one first:
   - a lint rule or type
   - a metadata flag
   - a runtime check
   - a script
3. If the fix can be structural, use the structural fix alone and remove the instruction it replaces. The repeated instruction was a symptom.
4. If the lesson needs judgment and can't be encoded, make the instruction more prominent and add an example of the failure.

Changing lint config, instruction files, or skills needs authority over those files. Without it, propose the change in the existing report or task record. Never weaken or suppress an existing rule to make a check pass.

Structural checks supplement the writing and lint preparation in [preparation](../references/preparation.md); they don't replace reading the rules before authoring.

## Related

- skill://writing-skills when the lesson belongs in a skill
- [Build the lever](build-the-lever.md) and [tracking](../references/tracking.md)
