# Evidence

Use when debugging, after changing behavior, configuration, or a service, and
before claiming any result. [The shared contract](../contract.md) applies.
`skill://verification-before-completion` retains its trigger and requirements.

## Debug

1. Check the source for an obvious one-line fix before a multi-step
   investigation.
2. Test one hypothesis at a time with an observation that can refute it.
3. After three hypothesis-and-check cycles without a root cause, stop and state
   what you know and what you don't. This stopping point overrides an
   instruction to keep working.
4. Treat errors and observations the user reports as facts. Do not run checks
   only to confirm them.

A reported slow case is the accepted baseline. Measure with a relevant
scaled-down probe instead of reproducing the full slow run.

## Read what came back

- Read a log in full, or tail or search it for the relevant entries, because the
  first lines do not represent the rest.
- Some feedback arrives after the call returns. Wait for its documented delivery
  before calling it missing:
  - late diagnostics
  - background job results
  - Inbox replies

## Match evidence to the claim

- Exercise behavior changes on the real interface with one of these:
  - running the feature
  - calling the endpoint
  - loading the page
  - running a probe

  Startup, static, and configuration checks alone do not show behavior.
- Run checks after the final edit. Limit them to the changed code and its
  callers unless the active check policy requires more.
- Static checks are enough for changes with no runtime effect, such as
  documentation or type-only edits. A prose or refactor change does not require
  new tests or a full suite.
- After a configuration or service change, confirm that the running process
  restarted or reloaded and picked up the change before calling the fix done.
- Before testing an integration, confirm the process under test loaded its
  configuration and can run its configured dependency. Then run the user's
  actual workflow.
- Report a component check as a component check. Do not call it end-to-end success.
- List every behavior you did not exercise.

An assessment request does not authorize running a prototype. Do not start a new
review or evaluation campaign because procedures overlap. Note harmful duplicate
work in the task report or record for a later pruning proposal.

## Related principles

- [Prove it works](../principles/prove-it-works.md)
- [Fix root causes](../principles/fix-root-causes.md)
- [Explain the number](../principles/explain-the-number.md) for measurements
