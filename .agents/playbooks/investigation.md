# Investigation

Produce a cited explanation or a recommendation. The deliverable is the answer. Do not change the code.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md), [comparisons](references/comparisons.md), [process handling](references/process-handling.md). Load a principle when it applies:

- [Attack the premise](principles/attack-the-premise.md)
- [Foundational thinking](principles/foundational-thinking.md)
- [Prove it works](principles/prove-it-works.md)
- [Guard the context window](principles/guard-the-context-window.md)

## Trigger

A question about how something behaves or why it was built that way, a doubt whether a claim is true, or which of several options fits. Bug reports with a requested fix go to [bug fix](bug-fix.md). A running process with a live symptom goes to [runtime forensics](runtime-forensics.md), and an existing capture goes to [trace forensics](trace-forensics.md).

## Prepare

1. Restate the question to yourself as something evidence can answer. Note the premise it assumes.
2. Resolve the actual target: repository, revision, deployed version, and configuration in use. An answer about the wrong checkout is wrong.
3. Identify the evidence that would settle it, and which of it you can reach without changing anything.

## Steps

1. Read the code the question is about. Start at the entry point and follow callers and callees. Use language-server references where available.
2. Check for an obvious local cause in that code before starting a wider investigation.
3. For motivation questions, read history: commits, blame, pull requests and issues (`skill://issue-graph`), decision records, and tracker entries (see [tracking](references/tracking.md)). Quote the original author's words when the exact reason matters. A summary of a summary counts as one source.
4. For behavior claims, prefer observation over reading. Run a small, read-only probe through the real interface when source leaves doubt.
5. For a choice between alternatives, compare requirements, features, interfaces, and fit per [comparisons](references/comparisons.md). Existing usage is no reason to prefer an option. Label each claim as documented, source-confirmed, or verified.
6. When the question spans many files or sources, delegate bounded reading and keep only the reduced findings.
7. Test your own answer against the premise. If the premise is wrong, say so and give the evidence.

## Output

For an explanation, use the parts that inform the reader: overview, key concepts, how it works, where things are, gotchas. Cite `path:line`, commit, or URL next to each claim.

For a decision, give a recommendation with a short tradeoff table and explain why you chose it.

For a confidence check, give your judgment, the reasons, and what remains unverified.

## Conditions

- Evidence is missing or unreachable: report what you checked and what is unknown. Describe the observation that would settle it.
- The investigation precedes a code change: hand the findings back and wait. A code change needs an explicit instruction, then follows [bug fix](bug-fix.md) or [feature](feature.md).
- Design work follows: `skill://brainstorming` retains its trigger and gates.
- You notice unrelated problems: leave them out unless they change the answer.

## Done when

The question asked has an answer with cited evidence, inferences are labeled, and no file, service, or external record changed.

## Permissions

Read-only. No edits, commits, pull requests, comments, or prototype runs that the question did not request. Posting the answer anywhere under the user's name needs an approved draft.
