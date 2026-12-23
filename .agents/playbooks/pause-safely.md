# Pause safely

Leave work in a state that a session with no prior context can resume.

Shared rules: [contract](contract.md). References: [process handling](references/process-handling.md), [tracking](references/tracking.md), [evidence](references/evidence.md). Load a principle when it applies: [make operations idempotent](principles/make-operations-idempotent.md), [guard the context window](principles/guard-the-context-window.md).

## Trigger

The user asks to pause, wrap up for later, or checkpoint the work. Instructions such as "keep going" or "don't stop" are the opposite request.

"Stop" or "halt" means stop now. Issue no further work, including a checkpoint, commit, or cleanup. Report the current state from what you already know. Run the steps below only when the user asks for a resumable pause.

## Prepare

List what is in flight: edits, commands, background jobs, services, delegated agents, and open questions to the user.

## Steps

1. Stop at a safe boundary. Finish the current atomic step or back it out. Start nothing new.
2. Cancel or settle delegated agents and finite jobs you started. Record the identifier and state of anything left running. Leave self-managed services alone.
3. Take no irreversible action to pause. Do not push, publish, open a pull request, merge, or delete.
4. Preserve the edits. Commit only if the task already authorizes commits, on a task branch, with `skill://conventional-commits`, staging your own changes by path. Say in the body if the tree is broken. Otherwise leave changes uncommitted and list them.
5. Write the resume note in the project's established location, or in the tracker entry if the repository uses Beads. Without either, write an untracked file in the worktree. A new session cannot rely on session-scoped notes alone.
6. Include in the note:
   - Intent and the user's exact constraints.
   - Progress, and what is verified compared with what is assumed.
   - Branch, worktree, and tree state.
   - Running jobs and external state.
   - Next steps, starting with the first action.
   - Key files and gotchas.
   - Authorizations granted and still pending.
7. Keep artifacts the user asked to have after resuming, such as questions, a checklist, or a procedure. Reuse an existing copy where it will survive. Otherwise save it beside the note and link it. Preserve requested wording, count, and order.
8. Check that decisions you need to keep are outside scratch storage before anything removes it.
9. Open the saved note and each linked file, and confirm that the requested material is all there.

## Conditions

- A worktree may be removed: keep the note and artifacts outside it.
- When the note would include secrets, record where the value is stored instead of the value.
- A step cannot be backed out: record its exact partial state and the check to run before repeating it.
- A run log or notebook already records the history: link it instead of copying it.

## Done when

The reply gives the note path, current position, what is on disk and what exists only in this conversation, commits made and whether the tree is clean, running jobs, and the first action on resume. Make the reply brief, since the work is only paused.

## Permissions

The pause request covers the checkpoint note and settling your own jobs. It does not authorize new publication, integration, or deletion.
