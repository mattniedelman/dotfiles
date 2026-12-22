---
name: explicit-git-staging
description: Stage named paths so unrelated working-tree changes are not committed.
scope: bash
condition: '\bgit[ \t]+(?:-C[ \t]+\S+[ \t]+)?add[ \t]+(?:(?:(?!\\n)[^\n;&|])*[ \t])?(?:-[a-zA-Z]*A[a-zA-Z]*|--all|\./?)(?=\s|$|[;&|)]|\\?[\x22\x27]|\\n)'
interruptMode: never
---

# Stage explicit paths

Inspect the diff and stage only paths owned by the approved change. Replace
`git add .`, `git add -A`, and `git add --all` with named paths. Use a reviewed
patch for mixed-ownership files. Do not include unrelated or pre-existing edits.

This lexical reminder does not parse shell quoting or cover every flag ordering.
Do not treat a missing match as authorization to stage unrelated work.
