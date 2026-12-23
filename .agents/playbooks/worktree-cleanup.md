# Worktree cleanup

Use this when the user asks to prune worktrees or reclaim disk space from development artifacts such as simulators and caches. This work deletes local state with no review afterward. Inspect before every removal. A request to report what uses space is read-only.

Read the [contract](contract.md), [evidence](references/evidence.md), and [process handling](references/process-handling.md) references. Related principles:

- [Prove it works](principles/prove-it-works.md)
- [Build the lever](principles/build-the-lever.md)
- [Encode lessons in structure](principles/encode-lessons-in-structure.md)
- [Guard the context window](principles/guard-the-context-window.md)

## Inputs

- The repositories in scope. Scope every search to them. Never search the home directory or filesystem root.
- What may go: worktrees, branches, simulators, specific caches. Anything the user said to keep.
- Worktrees the user or an active session marks as in use.

## Inspect

1. Record `df -h` for the affected filesystem.
2. List worktrees with `wt list` and `git -C <repo> worktree list --porcelain`. Take every path from that output, since guessed directory names miss worktrees.
3. For each candidate, record:
   - `git -C <path> status --porcelain --untracked-files=all --ignore-submodules=none` for tracked and untracked changes.
   - `git -C <path> status --porcelain --ignored=matching` for ignored files such as `.env` or local settings that may exist nowhere else.
   - `git -C <path> ls-files -v` for skip-worktree (`S`) or assume-unchanged (lowercase) files that status hides.
   - Submodule changes, commits, and ignored files.
   - Stashes left by an interrupted rebase or merge with autostash, including in submodules.
   - Commits reachable only from the worktree's `HEAD` or reflog, as with a detached `HEAD`.
   - Lock state and merge state. Confirm both against the fetched remote and the PR.
4. Check use. Compare candidates with the user's list, running processes, and active or recent sessions. A background agent can use a sibling worktree whose name appears in no session list. Delegate large transcript reading so only the worktree list comes back.
5. Sort each candidate into remove or hold, with a reason. A tool's suggestion is advice, and the user's pinned or active set wins.

## Remove

6. A clean, merged, unused worktree with nothing in the list above can go within a cleanup request. Hold anything with changes, hidden edits, stashes, unreferenced commits, ignored files of unknown value, a lock, or signs of use.
7. For held work at risk, show the status lines and `git -C <path> diff HEAD --submodule=log`. Untracked files are absent from that diff. List them too. Get a decision for each.
8. Before removing, save approved commits to a named branch and confirm that the branch exists.
9. Remove confirmed worktrees with `wt remove`, following `skill://git-workflow`. Keep the branch (`--no-delete-branch`) unless branch deletion is authorized. Do not force-remove a dirty or locked worktree, force-delete a branch, or delete a directory to bypass a refusal. Report the refusal.
10. Delete a remote branch only with explicit authorization.

## Other reclaimable space

Clean these only when the request covers them, after listing size and contents:

- Apple simulators: test device clones (`xcrun simctl --set testing delete all`), `xcrun simctl delete unavailable`, and old runtimes from `xcrun simctl runtime list`.
- Xcode `DerivedData` and device support files.
- Editor caches and package caches for tools such as `pnpm`, `uv`, `brew`, and `yarn`, using each tool's own cleanup command.
- Agent snapshots and transcripts. Keep transcripts that session recovery needs, such as recent or active work.

Skip entries that do not exist on this machine.

## Completion

List worktrees again and record `df -h`. Report space before and after, what you removed, and one reason for each item held, such as active session, uncommitted work, or lock.
