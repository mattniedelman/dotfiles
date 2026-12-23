# Fix root causes

Use when debugging. The root cause is the first place the system did something it should not do, or failed to handle a state it should handle. Fix that place instead of the spot where the symptom surfaced. See the [library contract](../contract.md).

## Procedure

1. Check the code for an obvious local bug, then reproduce the failure.
2. Keep asking why until the answer is a wrong decision in the code or configuration. When stuck, instrument and read the actual state.
3. Decide whether the state that triggered the symptom is legitimate.
   - If it is, handle it where the code broke.
   - If it should never exist, find what produced it. A check at the symptom hides the bug.
4. Treat these as suspect fixes, because they commonly hide bugs:
   - guards and retries
   - swallowed errors
   - clamped values
   - discarded state
5. Look for the same fault elsewhere in the pattern. Fix every instance within the authorized scope and report others without editing them.
6. If finding the deciding fact took a deep dig, propose a cheap, always-on signal that would have shown it at first look.

A diagnosis request ends with the cause and evidence; it doesn't authorize the fix.

## Related

- skill://systematic-debugging and skill://test-driven-development
- [Attack the premise](attack-the-premise.md), [process handling](../references/process-handling.md), and [evidence](../references/evidence.md)
