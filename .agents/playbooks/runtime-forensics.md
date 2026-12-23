# Runtime forensics

Diagnose a live process from signals captured on it. Source reading supports the diagnosis and cannot replace the capture. The deliverable is a cited cause, and a fix is separate work.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md), [process handling](references/process-handling.md). Load a principle when it applies:

- [Prove it works](principles/prove-it-works.md)
- [Fix root causes](principles/fix-root-causes.md)
- [Explain the number](principles/explain-the-number.md)
- [Guard the context window](principles/guard-the-context-window.md)

## Trigger

A process that is running now spins, leaks, hangs, glitches, or produces wrong output, and you can observe it. For a capture taken earlier, use [trace forensics](trace-forensics.md).

## Prepare

1. Record the symptom, when it started, and how the user sees it. A reported failure or slowness is the baseline. Do not reproduce it only to confirm it.
2. Verify the target: host, process id, executable, version, start time, and whether another tool manages its lifecycle.
3. Read the relevant logs around the symptom, including delayed delivery paths that the service documents.
4. Check the code and configuration for an obvious local bug.
5. Decide what each capture method costs the process. A heap snapshot can pause it, and a debugger can stop it. Tell the user before doing either to a process they depend on.

## Steps

1. Capture the signal that matches the symptom:
   - Spinning process: take a CPU profile or repeated stack samples.
   - Leak: heap snapshots taken at intervals.
   - Browser or UI glitch: record a DevTools trace and console output in the eval `browser` namespace. Add screenshots.
   - Hang: thread stacks and wait reasons (`debug` tool or the runtime's dumper).

   A restricted worker may lack `browser` or `debug`. Use a capture tool the session does have, or report which capture could not run and ask the parent or user for it.
2. Save the artifact and note its path, time, and capture command.
3. Reduce it to the specific cause. Examples are the hot function or the retainer chain from the leaked object to a garbage collection root. A loop that runs without input is another. Parse large artifacts in a subagent and keep the reduced finding.
4. State one hypothesis and the observation that would refute it.
5. Prove the mechanism with the least invasive probe: counters, added sampling, or a read-only evaluation. Injecting code or patching the live process changes the system, as does restarting it. Each needs authorization first.
6. Map the finding to source: file, symbol, and the line that allocates, schedules, or blocks. Confirm the running build matches that source.

## Conditions

- The symptom is intermittent: arrange a bounded capture and state what will trigger it. Wait about 1 to 2 minutes, then report the current state and let the user decide whether to keep waiting.
- If the process has already crashed or exited, keep the logs and core dump, and investigate the cause before adding any supervision or restart wrapper.
- The evidence supports the hypothesis but the probe was not authorized: report it as the strongest hypothesis, unconfirmed.
- The artifact holds secrets or user data: keep it local and do not paste values into replies.
- If the cause is known and the user asks for a fix, hand off to [bug fix](bug-fix.md) or [performance issue](perf-issue.md).

## Done when

The reply gives the signal captured, the reduced finding, how the mechanism was proved or why it was not, the source location, and artifact paths. Temporary probes you added are removed and their removal is confirmed.

## Permissions

Observation only. You need explicit authorization to attach to a process the user did not identify. Stopping or restarting any process, or editing its code, also needs explicit authorization.
