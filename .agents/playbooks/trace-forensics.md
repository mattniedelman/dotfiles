# Trace forensics

Diagnose from an existing capture, such as a CPU profile, trace, heap snapshot, spindump, core file, or log export. Read this fixed dataset without regenerating it.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md). Load a principle when it applies:

- [Explain the number](principles/explain-the-number.md)
- [Fix root causes](principles/fix-root-causes.md)
- [Prove it works](principles/prove-it-works.md)
- [Guard the context window](principles/guard-the-context-window.md)

## Trigger

The user supplies a capture, or points at one, and wants to know the cause. A process you can observe now goes to [runtime forensics](runtime-forensics.md).

## Prepare

1. Record the artifact path, size, format, capture time, and the build that produced it.
2. Ask the user for the symptom and the capture conditions only if you cannot get them from the artifact.
3. Keep the original unchanged. Write derived files beside it or in scratch storage.
4. Treat the content as sensitive. Captures can hold tokens and user data.

## Steps

1. Identify the format and load it with a parser built for it. Look for an existing tool first. If you have to write a parser or converter, load `skill://writing-tools` before writing it.
2. Turn the raw artifact into a queryable form, such as a SQLite table with a row per sample, frame, or node. Query before reading raw bytes.
3. Narrow to the cause:
   - Time: rank frames by self and total time, then walk the call tree down the hot path.
   - Leak: follow the retainer chain from the leaked object to a root.
   - Spindump or core: find the thread stuck on CPU or blocked, and its wait reason.
4. Check that the sample counts and time window support the conclusion. Say what a figure measures before using it.
5. Attribute to source using the artifact's own symbols. A frame without a mapping is not yet a diagnosis: resolve symbols for the matching build, or say that the artifact lacks them.
6. If a paired before and after capture exists, diff them to confirm the cause. Check that the pair came from comparable conditions.
7. For large artifacts, delegate parsing and keep the reduced finding in the main thread.

## Conditions

- With only one capture, call the result the strongest hypothesis the artifact supports.
- The build that produced the capture is not available: report symbol and line attribution as approximate.
- The capture is truncated or missed the event: state the gap and the capture that would close it. Do not re-run the workload without a request.
- If the user asks for a fix, hand off to [bug fix](bug-fix.md) or [performance issue](perf-issue.md).

## Done when

The reply gives the artifact and format, the reduced finding with its numbers, the source location, derived artifact paths, and whether a paired capture confirmed it.

## Permissions

Read-only on the artifact and source. Uploading a capture to an external service needs explicit approval.
