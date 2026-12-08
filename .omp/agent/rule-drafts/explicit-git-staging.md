---
name: explicit-git-staging
# Draft only: this directory is outside native rules discovery.
description: Stage named paths so unrelated working-tree changes are not committed.
scope: bash
condition: '\bgit\s+add\s+(?:[^\n;&|]*\s)?(?:-A(?:\s|$)|--all(?:\s|$)|\.(?:\s|$))'
interruptMode: never
---

# Stage explicit paths

Inspect the diff and stage only paths owned by the approved change. Replace
`git add .`, `git add -A`, and `git add --all` with named paths. Use a reviewed
patch for mixed-ownership files. Do not include unrelated or pre-existing edits.

This lexical reminder does not parse shell quoting or cover every flag ordering.
Do not treat a missing match as authorization to stage unrelated work.
