# Prove it works

Use after completing work and before calling it done. Check the real thing directly by running the feature or reading the actual value. Inspecting the diff also counts. See the [library contract](../contract.md) and [evidence](../references/evidence.md).

## Guidance

- Proxies don't count: file modification times, self-reports, cached output, or a successful compile.
- Read the real state and the exit code before reporting that something merged, sent, or started. Truncated output such as `| tail -1` and your own echo are not proof.
- When a check fails, suspect the observation method before the system.
- A failing check proves the instrument only when the failure content is the disagreement you predicted. Quote the assertion's diff (`Extra items in the right set`) instead of the assertion (`assert {...} == {...}`).
- A convergence probe keys on behavior that only the new artifact can produce. An identity field that the old one also emits is not proof.
- When you can, script the check to make the comparison repeatable. Keep the output where the user can see it, and commit it only when the trail must be auditable later.

## Verify the process

A correct result can rest on a broken process. Examples are a clause rebuilt from a pasted copy instead of the durable record, or a constraint met by chance from a file never read. For each fact you relied on, identify its source record and confirm that the project's rules point there.

## Scope

Match the check to the changed behavior or claim. A component check doesn't prove the end-to-end path. State what remains unexercised.

## Related

- skill://verification-before-completion
- [Explain the number](explain-the-number.md)
