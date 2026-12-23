# Configuration or service change

Change settings or a running service, then show that the running system uses the change and that the user's workflow works.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md), [process handling](references/process-handling.md), [tracking](references/tracking.md). Load a principle when it applies:

- [Boundary discipline](principles/boundary-discipline.md)
- [Make operations idempotent](principles/make-operations-idempotent.md)
- [Separate before serializing shared state](principles/separate-before-serializing-shared-state.md)
- [Fix root causes](principles/fix-root-causes.md)
- [Prove it works](principles/prove-it-works.md)

## Trigger

An explicit instruction to set up, configure, or change a tool, daemon, deployment setting, or integration. A question about current settings or a proposed design is read-only.

## Prepare

1. Resolve the file that takes effect. Follow symlinks, include order, environment overrides, and managers such as dotfile tools. Edit the source that generates or controls it.
2. Read the documentation for the installed version: keys, defaults, reload behavior, and validation command.
3. Record the current state: effective configuration, service status, version, and relevant logs.
4. Check that referenced dependencies exist and execute: binaries, paths, endpoints, permissions.
5. Plan the way back, and flag any step that cannot be undone.
6. Load the matching skill for the tool, such as `skill://mise-dotfiles`, `skill://skillshare`, or `skill://observability`.

## Steps

1. Make the smallest change that meets the request. Keep existing conventions and unrelated settings.
2. Keep secrets in the established secret store. Do not print their values.
3. Validate syntax with the tool's own checker.
4. Apply through the service's documented reload or restart path. Leave self-managed lifecycles to their manager.
5. Confirm the running process loaded the change: effective-config query, startup log line, or reported version. A correct file on disk is not proof.
6. Run the user's actual workflow end to end. A process health check or passing component test covers only that component.
7. Read logs from the time of the change, including delayed output.

## Conditions

- A restart interrupts users or sessions: get agreement on timing first.
- For slow startup, wait about 1 to 2 minutes. Then report state and expectation, and let the user decide whether to continue.
- When the service exits unexpectedly, find the architectural cause before adding `nohup`, `setsid`, process-id files, or restart wrappers.
- When the change fails, restore the recorded state and confirm it loaded. Report the cause.
- Ask before crossing another permission boundary, such as spending or changing an unrelated system.
- End-to-end use needs a credential or person you lack: finish what you can and state what remains unexercised.

## Done when

The report gives the files changed, how the change was applied, evidence that it loaded, the workflow result, the rollback path, and unexercised behavior.

## Permissions

An explicit setup instruction covers the in-scope prerequisites and checks. Production changes, paid resources, publication, and removal of data need explicit authorization.
