# Authoring or modifying a skill

Create or change a `SKILL.md` and its supporting files.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md). Load a principle when it applies:

- [Encode lessons in structure](principles/encode-lessons-in-structure.md)
- [Subtract before you add](principles/subtract-before-you-add.md)
- [Reduce reader load](principles/minimize-reader-load.md)
- [Laziness protocol](principles/laziness-protocol.md)

## Trigger

The user asks to create, change, or check a skill. When a repeated workflow lacks a skill, propose one. Do not write it without a request.

## Prepare

1. Resolve ownership before editing. Possible owners:
   - the user
   - a plugin installer
   - a sync tool such as `skill://skillshare`
   - a generator
   - a dotfiles repository that symlinks the file

   Edit the source through its owner. Do not patch an installed or generated copy.
2. Leave user-authored skills and Superpowers skills unchanged unless the request names them.
3. Load `skill://writing-skills` and follow it, including its testing gate. Load `skill://writing-whip`.
4. Resolve the Vale configuration that applies to the path. `SKILL.md` files also get the `Prompts` style, which checks frontmatter and instruction habits.
5. Search the catalog for a skill that already covers the behavior. Extend that skill when the request allows it.

## Steps

1. State the situation that should trigger the skill and the decision it should change.
2. Run the baseline that `skill://writing-skills` requires before writing. Reuse a baseline already recorded for this change.
3. Write `name` and a `description` that states only when to use the skill.
4. Keep prose that changes a decision. Say what to do. Give a reason only when the rule is confusing without it. Match the tone to the scope.
5. Point at structural sources such as types, configuration, and READMEs. Do not restate them. Refer to other skills by name.
6. Put heavy reference material and reusable tools in supporting files, and principles and brief examples inline.
7. Verify with the method's scenarios after the final edit, then fix what they expose.
8. Check that frontmatter parses, referenced files exist, and cross-skill links resolve. Run Vale on changed files.
9. Confirm the harness discovers the skill from its installed location when the request includes installation.

## Conditions

- A gate in `skill://writing-skills` conflicts with the user's instruction or would spend money on model runs: surface the conflict and wait. Do not skip the gate on your own.
- The check is subjective, such as tone: report the judgment and do not invent a numeric score.
- The new rule can be enforced mechanically: propose a lint rule or validator instead of prose.
- A pull request is requested: follow [opening a PR](opening-a-pr.md).

## Done when

The reply summarizes the skill, the design decisions, the baseline and verification results, the Vale result, and anything not exercised.

## Permissions

A request to change a skill covers editing it. Syncing to other machines or tools, publishing, and committing outside the task's authorization need their own approval.
