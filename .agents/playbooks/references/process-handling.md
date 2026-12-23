# Process handling

Use before waiting, launching a long job, or controlling a service, and when a
process exits unexpectedly. [The shared contract](../contract.md) applies.

## Before starting or stopping a service

1. Check whether the service starts and restarts itself.
2. If it does, leave its lifecycle alone: no start, stop, restart, or init.
3. If it does not, confirm the call is within the authorized change and that the
   service is the intended one.

## Waiting

1. Capture a long job's primary results in a file before launching it.
2. Use the command's event-driven wait, or poll a real condition with a hard
   deadline and a nonzero exit on expiry. A fixed count of sleeps is not a
   completion condition.
3. Keep each wait to about one or two minutes, then return control and report
   the current state. This overrides tool advice to use the longest timeout
   available.
4. Before waiting again, confirm that the resource still exists, is the right
   object, and is making progress. A rollout can replace the pod you were
   watching.
5. If the condition is still unmet, say what state it is in and what you
   expected, and let the user decide whether to keep waiting. Do not extend a
   stalled wait with more iterations.

Short sleeps inside a bounded poll, rate limiting, and deliberate timing tests
are legitimate.

## Unexpected exit

When a process exits unexpectedly, find out why and assess whether the
architecture is right before adding `nohup`, `setsid`, PID files, or
resumability.

## Related principles

- [Fix root causes](../principles/fix-root-causes.md)
- [Make operations idempotent](../principles/make-operations-idempotent.md) when
  a job may run again after interruption
