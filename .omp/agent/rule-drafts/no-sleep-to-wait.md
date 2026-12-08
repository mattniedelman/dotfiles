---
name: no-sleep-to-wait
# Draft replacement only: keep this outside rules/ until reviewed.
description: Wait for a real event with a short deadline instead of a long fixed sleep loop.
scope: bash
condition:
  - '(^|\s)sleep\s+[0-9]'
  - '\bfor\b[^\n]*(?:seq\s+[^\n]*|\{[0-9]+\.\.[0-9]+\})[^\n]*\b(?:sleep|wait)\b'
interruptMode: never
---

# Use bounded condition waits

Prefer the command's event-driven wait mechanism and stop when the expected
condition is observed. Keep one wait short enough to return control in about
one or two minutes. Before waiting again, identify the exact resource and verify
that it still exists and is making progress.

A fixed count of sleeps is not a completion condition. If polling is necessary,
use a real condition, a hard deadline, and a nonzero exit on expiry. Do not extend
a stalled wait with more iterations. Capture long jobs' primary results in a
file before launching them.

Rate limiting, deliberate timing tests, and short intervals inside a bounded
condition poll are legitimate uses of sleep. This lexical rule can warn on those
cases too; inspect the purpose rather than rewriting code to evade the matcher.

This replaces the existing no-sleep-to-wait rule only after review. Do not load
both copies and generate duplicate reminders.
