# Guard the context window

Use when context is filling with large outputs, long files, or repeated reads, and when planning delegated work. Overflow degrades reasoning and causes detail loss in compaction. It also stalls progress. See the [library contract](../contract.md).

## Guidance

- Size phases and cap their scope. Limit the files per phase, set turn budgets for delegates, and count the cost of each mechanism you use.
- Keep bulk output out of the main thread. Read ranges, filter searches, and save large results to files or artifacts.
- When delegation is available and permitted, send bulk reading to subagents and keep their summaries and file pointers in the main thread instead of raw payloads.
- Don't re-read content you already hold.
- Record in the existing task record any state needed after compaction; see [tracking](../references/tracking.md).

A limit on context never justifies dropping a required gate or check. Verify a delegate's claim before relying on it; see [prove it works](prove-it-works.md).

## Related

- skill://dispatching-parallel-agents and skill://subagent-driven-development
