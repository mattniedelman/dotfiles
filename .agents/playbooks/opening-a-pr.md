# Opening a PR

Use this when the user asks to open or prepare a PR. It also applies when another playbook reaches a handoff and the request covers a PR, but finished code alone never authorizes one.

Read the [contract](contract.md), [preparation](references/preparation.md), and [evidence](references/evidence.md) references. Related principles:

- [Prove it works](principles/prove-it-works.md)
- [Reduce reader load](principles/minimize-reader-load.md)
- [Subtract before you add](principles/subtract-before-you-add.md)

## Inputs

- The repository, branch, worktree, target branch, and remote.
- Which actions the request covers: commit, push, PR creation. Each is separate unless the user asked for them together.
- The repository's PR template, title convention, and required checks.

## Steps

1. Work in a dedicated worktree on a named branch, following `skill://git-workflow`. Keep unrelated work out.
2. Confirm that no delegated agent still writes to the worktree, including agents that your delegates started. Stop only agents this task launched, then read `git status` and the tree.
3. Read the full diff against the target. Remove dead code, debug output, narrating comments, accidental files, and secrets that this change introduced.
4. Commit in small coherent units with `skill://conventional-commits`, when commits are authorized. Do not rewrite published history to tidy it.
5. Run the checks that cover the diff, and exercise changed behavior, after the last edit. Follow `skill://verification-before-completion`. Report new failures, baseline failures, and checks not run separately.
6. Use `skill://requesting-code-review` when its triggers apply, and `skill://finishing-a-development-branch` for the integration choice. Reuse results that are still current.
7. Draft the title and body with the guidance in `skill://writing-whip`. Follow the repository template. Without one, use a `type(scope): subject` title and a body of under 40 lines. Include the affected symbol in the title when one contains the change. Use these body sections in order, omitting empty ones:
   - `## Why`
   - `## What changed`
   - `## Scope`
   - `## Tradeoffs`: only rejected alternatives a reviewer would ask about
   - `## Blast radius`
   - `## Verification`
8. Show the exact draft to the user and wait for approval of the words. A tool-call approval does not cover the text. A later change to the text needs approval again.
9. Push and open the PR only within their authorization. Pass the repository, base, and head explicitly. Open it ready for review unless the user or repository policy requires a draft.
10. Read the PR back and confirm base, head SHA, title, and body.

## Conditions

- A follow-up that needs an unmerged change uses that branch as its base. State the dependency and the merge order in the body.
- If the host or CLI refuses the request, report the exact error and the pushed state. Do not switch remotes or accounts to get around it.
- State that integration uses a merge commit with a conventional message. Do not merge it.
- Opening a PR does not start monitoring. That is [babysit](babysit.md), on request.

## Completion

Report the PR URL, base, head SHA, verification results, checks still running, and anything pending. If the draft awaits approval or an action is unauthorized, report the prepared state and the missing permission. In Beads repositories, record the branch, commit, URL, and results.
