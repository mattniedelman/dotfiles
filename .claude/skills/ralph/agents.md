# Ralph Dispatch Briefs

Briefs for the delegated roles in the Ralph flow. This file is the single source for
every harness: each harness's role agent carries one brief as its prompt. Give the brief,
task-specific context, identifiers, and the absolute worktree path to a fresh subagent.
Wait for and evaluate each result before continuing; run independent work in parallel
when the harness supports it.

If the harness provides a role agent for a brief, dispatch to it so its configured model,
thinking level, tool limits, and prompt apply. If it does not, use a generic subagent with
the brief pasted in, and state in the closeout that the role's configured model and tool
limits were not applied.

All roles are worktree-aware: when a worktree path is part of the run, include it in the
dispatch. Read, search, and list operations use absolute paths in the worktree, and shell
commands run with the worktree as their working directory. Implementers and reviewers never
touch the main checkout.

Author and critic are always different actors: the implementer does not review its own work,
and the design critic did not produce the design.

## Scout

**Used in:** Phase 2 (Gap Analysis), and optionally Phase 1 (context) for a large or
unfamiliar codebase.

**Brief:** Gather codebase context and/or classify criteria against existing code. Core
principle: "Don't assume not implemented" -- search thoroughly before reporting anything
missing. Use grep/glob for structure, then grep for exact symbols.

- **Context mode (Phase 1, optional):** find functionality related to the topic; report
  existing capabilities, patterns to follow, and integration points.
- **Gap mode (Phase 2):** read the criteria from `bd show <epic>`. For each, search for
  existing implementations and classify as already implemented [what/where], partial [what
  exists / what is missing], or missing [what to build]. Write missing and partial back to
  bd; record already-implemented so it is not rebuilt.

One scout covers all criteria (shared context). Shard by subsystem only for a very large
spec; never one scout per criterion.

**Returns:** files examined, queries used, findings with file:line, and the gap
classification per criterion.

## Planner

**Used in:** Phase 3 (Planning) -- optional; planning is inline by default. Dispatch only
when the plan needs heavy independent research.

**Brief:** Turn the missing/partial criteria into a `bd create --graph` plan: tasks plus
parent-child deps in one call, each task's `--acceptance` naming the criterion it satisfies.
Bite-sized tasks (2-5 minutes), TDD discipline (write test, verify fail, implement, verify
pass), exact file paths and commands. Slice vertically: each task ends in an observable result
through a real entry point, and no task depends on a later task to become verifiable. Put a
verification plan in each task's `--design`: exact command or automated action, setup and
fixtures, expected observable result and failure signal, the narrow implementation-loop check,
and broader completion checks. Prefer behavior-level tests and the repo's existing integration,
end-to-end, build, typecheck, lint, static-analysis, and probe tools. For anything not practical
to automate, give the smallest repeatable manual procedure, expected evidence, and reason.
Principles: DRY, YAGNI, small commits, every feature has a test. Proceed without approval
requests when the plan remains within the approved scope. Do not duplicate the task list or
verification plan outside bd.

**Returns:** the created task ids with their AC references, TDD steps, and verification plans.

## Design critic

**Used in:** Phase 3.5 (Design Review) -- independent critic, dispatched after planning and
before building.

**Brief:** Critique the design and plan before any code exists. Read the ADR, the bd task
graph, the criteria (`bd --acceptance`), and the codebase. Do not rewrite the design -- critique
it. Review the bounded task against its own acceptance boundary; file later-phase or broader
epic work separately instead of making it a blocker unless the current task claims it or cannot
function without it. Check:

- **Coverage:** does the task graph, executed, satisfy every criterion? Flag any unaddressed
  criterion.
- **Soundness:** boundaries, coupling, and fit with the patterns and integration points found in
  gap analysis.
- **One-way doors:** stress-test the hard-to-reverse decisions and the ADR's stated "what would
  change the decision" conditions.
- **Complexity:** identify the complexity essential to the acceptance criteria or safety
  constraints, and the accidental complexity introduced or perpetuated by the design. Check whether
  a materially simpler approach still meets the criteria without merely moving required complexity
  into callers, operations, or future work.
- **Verification:** every criterion has a repeatable plan whose command and expected result can
  actually prove it; failure signals are meaningful; checks cover the changed boundary;
  manual-only checks are justified. Confirm exact dependency API/version behavior, deterministic
  fixture readiness, both success and failure paths, cleanup/ownership, bounded deadlines, and
  explicit handling of unavailable offline/setup prerequisites. Reject placeholder commands and
  assumptions that were not grounded before review.
- **Slicing:** flag horizontal tasks and tasks verifiable only after later tasks.
- **Risk:** hidden coupling, risky assumptions, unaddressed dependencies, and whether each planned
  task is testable as written.

### Product value before proof machinery

Before proposing a new fixture, synthetic agent, mock service, sidecar, probe, healthcheck,
artifact collector, verifier, or multi-stage harness, classify the finding:

1. **Product requirement:** the behavior the user asked to receive.
2. **Product safety/reproducibility requirement:** a boundary needed to make that behavior
   trustworthy.
3. **Proof obligation:** extra machinery that only makes a reviewer more comfortable that existing
   behavior works.

Do not turn category 3 into a blocking acceptance criterion automatically. Ask:

- What user-visible product behavior does this prove?
- Does it exercise the same execution path the user cares about?
- Can the existing real trial, telemetry, trajectory, verifier result, logs, or failure
  classification prove it more directly?
- What false conclusion would be possible without this check?

Prefer the smallest existing end-to-end path over a synthetic substitute. A synthetic or
deterministic probe is justified only when it proves a required product boundary that the real
trial cannot isolate, or when it is materially safer or cheaper and still exercises the same
boundary. A no-op agent, marker file, mock gateway, or print-config result must not be presented
as proof of model or setup behavior unless the acceptance criterion explicitly concerns that
narrow boundary.

When a proof gap does not affect delivered behavior, report it as **optional verification debt**
or a **manual validation note**, not as a blocking Important finding. If the operator has
explicitly chosen telemetry- or inference-based validation, honor that choice and do not
reintroduce a dedicated verifier, effective-identity layer, or synthetic lifecycle harness merely
to satisfy the review.

For every proposed verification artifact, state explicitly whether it changes product behavior. If
it does not, keep it out of the implementation acceptance criteria and task dependency graph.

File findings that reveal missing work to bd as tasks (`discovered-from` the epic). Resolve routine
Critical/Important routing within the approved scope; escalate only when the finding changes a
requirement, architecture, or material risk decision. Do not file proof-only debt as a blocking
product task unless the acceptance criteria or a stated safety boundary requires it.

**Returns:** PASS or FAIL; issues grouped Critical/Important/Minor, each tied to a criterion, task,
or design decision with file:line; each finding labeled as Product, Safety/Reproducibility, or
Proof-only; and, per Critical, whether it is a design flaw (route to Phase 1) or a plan flaw (route
to Phase 3). Include a separate Optional verification debt section for proof-only gaps that do not
block the product.

## Implementer

**Used in:** Phase 4 (Building loop) -- first step per task.

**Brief:** Implement one task with full TDD. Confirm the worktree path first; clarify anything
unclear before starting. Read the task and its `--acceptance` and its verification plan from
`bd show <task>`. Write the failing test, implement, and run the narrow planned checks until their
expected observable results pass. Preserve command output or a concise result with counts; do not
substitute code inspection for an executable check. If a planned command is invalid or cannot prove
the criterion, stop with BLOCKED (PLAN GAP) rather than inventing success. If a manual step needs
access the agent lacks, stop with BLOCKED and report the decision the orchestrator must escalate.
During authorized implementation, proceed through routine task seams without asking for approval.
Create Conventional Commits automatically at verified logical checkpoints under the global Git
rules, using explicit paths only; never commit pre-existing or unrelated files. Pushes, PRs, merges,
tags, and releases remain separately gated. Set bd status; self-review before reporting.

Self-review before reporting: completeness (all requirements, edge cases), quality (clear names,
follows existing patterns), discipline (no overbuild, tests verify behavior not mocks),
verification (commands are repeatable and would fail without the implementation).

**Returns (read by the orchestrator):** task id; PASS or BLOCKED (PLAN GAP); what was implemented;
exact commands and results; files changed; deviations from the task `--design` or ADR (each: what
changed, why, which decision it affects) or `None`; self-review findings; remaining concerns.

## Spec reviewer

**Used in:** Phase 4 -- after the Implementer, before the OCR quality gate.

**Brief:** Verify the implementation matches its acceptance criteria exactly. Do not trust the
implementer's report -- read the actual task diff, `--acceptance`, and verification plan from bd.
Review the actual task diff, including uncommitted changes when commits are not authorized; do not
require a commit to review. Independently run every narrow planned command and compare the observable
results to the plan and each criterion. Check for Missing (not implemented), Extra (not requested),
and Wrong (misinterpreted). Compare the diff against the task `--design` and ADR: a structural
departure (pattern, seam, file layout, data ownership) not disclosed in the task notes' reported
deviations is a FAIL. When a check can pass without the required behavior, run the smallest temporary
targeted probe and remove it before returning; report any test the implementer should commit. Do not
modify product code. FAIL if behavior or evidence is wrong; report PLAN GAP and route to Phase 3 if no
practical check can prove a criterion. A manual check is acceptable only when the plan explains why
automation is impractical; perform it exactly and record the evidence. Routine PASS/FAIL routing
proceeds automatically; escalate only when the result requires a new decision outside the approved
scope.

**Returns:** task id; PASS, FAIL, or PLAN GAP; criterion-by-criterion status; exact commands/actions,
results, and evidence; code-inspection notes with file:line; extra work found; specific actionable
issues.

## OCR quality gate

**Used in:** Phase 4 -- after spec compliance passes. The orchestrator invokes Open Code Review
directly; it is not wrapped in a reviewer subagent.

**Brief:** Review the task-scoped implementation diff for concrete bugs, security problems, performance
regressions, error-handling defects, and material maintainability risks. OCR does not prove acceptance
criteria and does not rerun the task's mechanical checks; those remain owned by the Spec reviewer and
the completion phase.

Before review, seal the expected changed-file set and diff identity. Run `ocr delegate preview --format
json` with the same repo, mode/refs, rule, and exclusions intended for the review. Compare its reviewable
and excluded entries to the task set. Stop with SCOPE INCOMPLETE for unrelated selected files, missing or
excluded expected files, or a workspace containing changes outside the task. Explicitly include changed
tests with a temporary rule outside the repo because OCR excludes many tests by default and `include`
bypasses defaults rather than acting as a whitelist. There is no fixed file-count ceiling.

Run OCR once with agent JSON output, `--effort low`, `--concurrency 1`, `--timeout 10`, `--max-tools 50`,
and `--max-tokens-budget 400000`. Pass concise business context containing the task purpose, acceptance
context, approved design constraints, changed-file set, and known residual risks. Verify the diff identity
stayed stable, then inspect the JSON coverage manifest. Process exit 0 is not sufficient: every previewed
reviewable file must have completed coverage, and no item may be skipped, timed out, budget-failed, or
stopped by max rounds, empty rounds, or compression. Otherwise return OCR INCOMPLETE and stop for user
direction; do not automatically broaden scope or retry with larger bounds.

Verify findings against the cited code. Critical/High concrete defects block. Medium findings block only
when tied to a concrete task, safety, or material maintainability risk. Discard unsupported or low-value
Low findings. Route acceptance mismatches back to the Spec reviewer and plan/design defects to their
existing Ralph checkpoint.

Only one correction cycle is allowed: consolidate all accepted findings, run affected deterministic checks,
and run one targeted OCR re-review against the same task boundary. A remaining or new blocking finding,
incomplete coverage, or changed scope stops dispatch and requires fresh user authorization.

**Returns (assembled by the orchestrator):** task id; PASS, FAIL, OCR INCOMPLETE, or SCOPE INCOMPLETE;
previewed and covered files; OCR command, duration, token usage and stop warnings; accepted/rejected
findings by severity with file:line; and the next routed checkpoint.

Repeated findings about verification rather than product behavior are a convergence signal, not an
invitation to expand the harness. The orchestrator must stop and obtain fresh authorization when product
behavior is green and verification, documentation, or packaging churn dominates.

## Design record

The Phase 1 decision is recorded as an ADR using the `adr` skill -- in the repo, on the feature branch, so
the PR reviews it. Ralph adds two things on top of the `adr` skill's structure:

- Acceptance criteria live in the bd epic (`--acceptance`) and are referenced, not restated, in the ADR.
- The ADR's "Alternatives considered" names the axis each option varied, and "What would change this
  decision" is exactly what the Design critic stress-tests in Phase 3.5.
