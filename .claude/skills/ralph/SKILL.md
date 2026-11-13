---
name: ralph
description: Specs-based feature development with TDD and planned mechanical verification -- design, plan, implement, and independently prove a feature end-to-end with codebase-grounded exploration and review gates. Uses bd for acceptance criteria, verification plans, and task traceability, subagents for gap analysis, design/spec review, and implementation, and Open Code Review for bounded implementation-quality review. Use for new features and significant changes that need spec discipline; not for trivial changes, spikes, or hotfixes.
allowed-tools: Agent, Bash(bd:*), Bash(ocr:*), Bash(git:*), Read, Edit, Write, Grep, Glob
---

# Ralph Development Flow

Specs-based development with TDD and executable evidence. "Don't assume not
implemented" -- understand what exists before building anything. Prefer a check
that a machine can repeat over a claim based only on code inspection or a report.

## Requirements

- **bd** -- acceptance criteria (`--acceptance`), the task graph (`--graph`), typed
  dependencies, and status.
- **ocr** (Open Code Review) -- the bounded quality gate in Phase 4.
- **git** -- branches, worktrees, and Conventional Commits under the global Git rules.

If a required CLI is missing, stop and ask before starting.

## Dispatch model

Delegate each specialized role to an independent subagent, with the brief from
`agents.md`. Pass the brief, task-specific context, identifiers, and the absolute
worktree path. Wait for and evaluate each result before continuing. Run independent
work in parallel when the environment supports it.

Use the harness's role agent for a brief when one exists, so its configured model,
thinking level, and tool limits apply. If the harness has none, use a generic
subagent with the brief pasted in, and state in the closeout that the role's
configuration was not applied.

Roles named in this document: **Scout**, **Planner**, **Design critic**,
**Implementer**, **Spec reviewer**, and the **OCR quality gate** (run by the
orchestrator, not delegated). The briefs are in `agents.md`.

Traceability spine: **bd** holds acceptance criteria (`--acceptance`), the task
graph (`--graph`), typed dependencies, and status. The **repo** holds the
narrative spec and the design decision record (ADR), on the feature branch,
reviewed in the PR. Notes outside the repo are not part of the automated flow.

## When to Use

- Build something end-to-end with spec discipline and quality gates.
- A non-trivial feature that needs full TDD plus design and spec review and a bounded OCR quality gate.

## When NOT to Use

- **Trivial changes** -- a one-function fix or typo; implement directly.
- **Exploratory spikes** -- no acceptance criteria yet; brainstorm first, then return.
- **Hotfixes** -- fix directly, file a follow-up spec.
- **Work already in-flight** -- a plan and bd tasks exist; resume from Phase 4.

## Phase 1: Spec + Design Exploration

Collaborative and inline -- you are in the loop choosing the design.

1. Gather context. For a normal feature, explore inline (grep/read). Dispatch a
   Scout only for a large or unfamiliar codebase, and give it neutral, descriptive
   questions (how does X work today, where is it, what patterns does it use), not
   the feature request or acceptance criteria. Phase 2 gap analysis still uses the
   criteria.
2. Brainstorm with the user: share context, ask questions **one at a time**
   (purpose, constraints, success criteria), present incrementally (200-300
   words per section).
3. Explore the design, grounded in this codebase, not in the abstract:
   - Produce enough genuinely-different alternatives to cover the design space
     (count is not fixed). Force difference by varying **named axes** that matter
     here -- where logic lives, data-flow direction, state ownership, build vs
     reuse, sync vs async. Cosmetic variants are one design.
   - Separate **one-way doors** (hard to reverse: public interface, schema,
     dependency direction) from two-way doors. Deliberate on the one-way doors;
     pick fast on the rest.
   - Evaluate each against the acceptance criteria, constraints, blast radius,
     and mechanical verifiability -- not aesthetics. Identify the observable
     evidence that would prove each criterion before choosing the design.
4. Record the decision as an ADR in the repo using the ADR template in `agents.md`: chosen
   design, alternatives (with the axis each varied), why this one, and **what
   would change the decision**. Acceptance criteria stay in bd, not restated.
5. Create the bd epic: acceptance criteria in `--acceptance`, scope and
   dependencies in `--design`.

**Exit:** ADR recorded on the branch (committed only with explicit authorization),
bd epic created, and no unresolved decision remains.

## Phase 2: Gap Analysis

Delegate to one Scout (not one per criterion -- gap analysis shares codebase
context; per-AC fan-out re-pays exploration cost and cannot share findings). For a
very large spec spanning disjoint subsystems, shard by **subsystem**, never per
criterion.

The Scout reads the criteria from `bd show <epic>`, classifies each as already
implemented / partial / missing, and writes missing and partial back to bd.
Already-implemented criteria are recorded and not rebuilt.

**Exit:** every criterion classified; already-implemented criteria are not rebuilt.

## Phase 3: Planning

Inline by default -- planning needs the accumulated spec and gap context. The
orchestrator records the plan and proceeds when it is within the approved scope.
Delegate to a Planner only if the plan needs heavy independent research.

Turn the missing/partial criteria into a task graph with
`bd create --graph plan.json`: all tasks and parent-child deps in one call, each
task's `--acceptance` naming the criterion it satisfies. Bite-sized tasks with
TDD discipline. Slice tasks vertically: each task ends in an observable result
reached through a real entry point (a test, command, or request), and no task may
depend on a later task to become verifiable. Avoid horizontal tasks such as "add
all types" or "add all endpoints"; if a task cannot be checked on its own, merge
or re-slice it. Each task's `--design` includes a verification plan with:

- the exact command or automated action that proves the criterion;
- required setup, fixtures, and environment;
- the expected observable result and failure signal;
- the narrow check for the implementation loop and any broader check deferred
  to completion.

Prefer behavior-level tests, integration or end-to-end checks, builds,
typechecks, linters, and deterministic probes using the repo's existing tools.
Do not accept "inspect the code" when an executable check is practical. If a
criterion cannot be automated, record the smallest repeatable manual procedure,
expected evidence, and why automation is impractical. Do not duplicate the task
list or verification plan into a separate doc -- bd is the plan.

### Pre-review feasibility gate

Before dispatching the Design critic, ground every non-trivial verification
fixture and command in the actual implementation environment:

- Read the exact dependency API/version and existing harness path the plan will
  use; do not plan against remembered or assumed method names, timing, or
  lifecycle behavior.
- Check that each fixture can deterministically reach the intended state and has
  an observable readiness boundary. A timeout, cache directory, mock summary,
  or final output alone is not proof of the behavior under test.
- Check both success and failure branches, including cleanup, offline/setup
  prerequisites, process ownership, and the difference between a blocked
  prerequisite and a product failure.
- Check that every command is executable as written, uses durable or explicitly
  guarded prerequisites, has a bounded deadline, and names expected counts or
  markers when empty discovery or skips could pass.
- For a bounded task, separate its acceptance boundary from later-phase or
  parent-epic work. File genuinely later work instead of silently expanding the
  current task, and never claim deferred behavior is already satisfied.

Do not run gated, paid, destructive, deployment, or activation work merely to
complete this feasibility gate. If feasibility itself needs authorization,
escalate before design review.

**Exit:** bd task graph created under the epic, every task AC-traced with a
repeatable verification plan, and the feasibility gate passed.

## Phase 3.5: Design Review

Delegate to a Design critic -- an independent critic that did not produce the
design. It reads the ADR, the bd task graph, the criteria (`bd --acceptance`),
and the codebase, and checks:

- **Coverage:** does the task graph, executed, satisfy every criterion? An
  unaddressed criterion is a hole.
- **Soundness:** boundaries and coupling against the patterns gap analysis found.
- **One-way doors:** stress-test the hard-to-reverse decisions and the ADR's own
  "what would change the decision" conditions.
- **Complexity:** identify the complexity essential to the acceptance criteria or
  safety constraints, and the accidental complexity introduced or perpetuated by
  the design. Check whether a materially simpler approach still meets the criteria
  without merely moving required complexity into callers, operations, or future
  work.
- **Verification:** can every criterion be proved by the planned command and
  observable result? Are failure signals meaningful, and are manual-only checks
  justified?
- **Slicing:** flag horizontal tasks and tasks verifiable only after later tasks.
- **Hidden coupling, risky assumptions, unaddressed deps, testability.**

It returns a verdict plus issues by severity, each tied to a criterion, task, or
design decision. It does **not** rewrite the design. Findings that reveal missing
work are filed to bd as tasks (`discovered-from` the epic). Review the bounded
task against its stated acceptance criteria: do not make later-phase or broader
epic requirements blockers unless the current task claims them or cannot work
without them. Record such findings as deferred work with an explicit dependency
when appropriate.

FAIL routing by severity:
- **Critical in the design** -> Phase 1 (the decision was wrong).
- **Critical in the plan** -> Phase 3 (design ok, breakdown wrong).
- **Important** -> Phase 3; the orchestrator accepts, fixes, or defers it when
  that choice stays within the approved scope. Escalate only when it changes a
  requirement, architecture, or material risk decision.
- **Minor** -> record on the ADR and proceed.

When review fails, collect the complete report, investigate the shared root
causes, and make one consolidated plan revision covering all accepted findings.
Do not revise and redispatch one finding at a time. Rerun the feasibility gate on
the corrected commands, fixtures, APIs, and scope before requesting another
review.

A circuit breaker caps the review<->revise loop and escalates to you instead of
thrashing.

**Exit:** PASS, or Critical/Important issues resolved or routed. Auto-proceed
when the resolution stays within the approved scope; escalate only for a genuine
design or scope decision.

## Phase 4: Building (Autonomous Loop)

After the user authorizes the Ralph workflow, implementation is autonomous by
default. Do not ask whether to continue phase by phase. This authorization covers
routine planning, implementation, review, correction, and verification within the
approved scope; it does not authorize externally visible or irreversible actions,
or a new material decision. Commit policy remains governed by the global Git rules;
pushes, PRs, merges, tags, and releases remain separately gated.

For each task (all delegated roles run in the worktree; implementers and reviewers never
touch the main checkout):

1. **Implementer** -- reads the task, its `--acceptance`, and verification
   plan from `bd show`; writes a failing test; implements; runs the narrow planned
   checks until they pass; records exact commands and results; creates verified
   Conventional Commits under the global Git rules using explicit paths only;
   self-reviews; sets bd status; reports deviations from the task design or ADR
   (or `None`). The orchestrator appends reported deviations to the task with
   `bd update <task> --append-notes "Deviation: ..."` so they survive compaction.
   BLOCKED (PLAN GAP) routes to Phase 3.
2. **Spec reviewer** -- independently runs the planned checks against the actual
   task diff, including uncommitted changes when commits are not authorized,
   and verifies their observable results against `--acceptance`
   and the actual diff, never the implementer's report. An undisclosed
   structural departure from the task design or ADR is a FAIL. It adds the smallest
   targeted check when the plan cannot distinguish a real implementation from a
   false positive. FAIL -> back to step 1; an inadequate plan -> Phase 3.
3. **OCR quality gate** -- the orchestrator invokes Open Code Review directly; do
   not wrap it in another reviewer subagent. Keep this distinct from spec review:
   OCR finds implementation defects, while spec review proves acceptance.

   a. Seal the task's expected changed-file set and diff mode (workspace, commit,
      or range), then run `ocr delegate preview --format json` with the same repo,
      refs, rule, and exclusions intended for review. Workspace mode is allowed
      only when its complete change set belongs to this task. Otherwise use an
      immutable commit/range or stop with SCOPE INCOMPLETE; do not manufacture a
      commit without authorization.
   b. Compare the preview to the sealed task set. Reject unrelated selected files,
      missing expected files, oversized/unsupported expected files, and changed
      tests excluded by OCR's defaults. Generate a temporary rule outside the repo
      that explicitly includes the task's changed tests; OCR `include` is a bypass,
      not a whitelist. Do not impose a fixed file-count ceiling.
   c. Run OCR once with `--audience agent --format json --output <outside-repo-path>
      --effort low --concurrency 1 --timeout 10 --max-tools 50
      --max-tokens-budget 400000`, the same diff arguments and rule/exclusions, and
      a background file containing only task purpose, acceptance context, approved
      design constraints, changed-file set, and known residual risks. The numeric
      bounds are calibrated defaults; changing them requires user approval, never an
      automatic retry.
   d. Verify the diff identity did not change after preview and parse the JSON
      manifest, not only the process exit code. PASS requires every previewed
      reviewable file to have completed coverage and no timeout, budget, max-rounds,
      empty-rounds, compression, skipped, or failed item. Any missing or partial
      coverage is OCR INCOMPLETE and stops for user direction.
   e. Verify each finding against the cited code. Critical/High concrete defects
      fail the gate. Medium findings are Important and block only when tied to a
      concrete task, safety, or material maintainability risk; discard unsupported
      and low-value Low findings. Route acceptance mismatches to spec review and
      plan/design defects to their existing Ralph checkpoint.

On the first OCR quality failure, collect all accepted findings and make one
consolidated correction. Run only affected deterministic checks and one targeted
OCR re-review against the same task boundary. If blocking findings remain, a new
blocking finding appears, or coverage is incomplete, stop and ask the user; never
start another correction/review cycle under the original authorization.

On any PLAN GAP, revise the affected tasks in Phase 3, rerun the feasibility
gate and design review for those changes, then resume Phase 4. Escalate only if
the gap requires a new requirement, architecture, or other decision outside the
approved scope.

**Authorization and convergence checkpoints:** There is no fixed numeric implementation/review
attempt budget for now. Continue only while the work makes verified progress and remains within
the approved scope. Stop and ask for explicit authorization when a corrected task fails review
again, a reviewer introduces a new material requirement after the approved acceptance criteria
already pass, a correction subagent aborts or times out after core behavior is green, OCR coverage
is incomplete, or review/harness work grows faster than product work. Also stop when 15 minutes
pass without a user-visible progress update. Report the delivered behavior, passing checks, exact
unresolved finding, review stages used, elapsed time, and the smallest bounded closeout. A prior
"autonomous" answer does not authorize an open-ended loop.

**Circuit breaker** (may trip before an explicit authorization checkpoint):
- Track consecutive iterations with **no new verified progress**. Two such
  iterations trip the breaker. Missing commits are never a stall signal when
  commits are not authorized.
- Verified progress resets the no-progress count. Examples: a newly passing
  behavior-level criterion, a completed implementation seam, or a spec/OCR
  quality gate that passes after a substantive correction.
- Repeated reports on the same task do not trip the breaker by themselves. They
  count only when they repeat the same unresolved root issue or add no verified
  progress.
- Plan churn is no progress: sending under-grounded fixture/API assumptions to
  review, then correcting one finding at a time, counts toward the breaker.

Do not raise or reset these limits without explicit user authorization. First improve
the feasibility pass, consolidate corrections, and narrow the task boundary. A tripped
breaker stops dispatch; report the exact unresolved fact and ask whether to authorize one
bounded closeout.

### Convergence escape hatch

Stop per-correction subagent fan-out and propose a bounded orchestrator-led
closeout when functional delivery has converged but the loop is dominated by
verification infrastructure or review churn. Trigger this checkpoint when two or
more of these are true:

- The requested product behavior passes its focused and integration checks, while
  remaining failures are primarily harness typing, documentation, packaging,
  provenance, or increasingly elaborate proof machinery.
- Reviews repeatedly discover a new edge in the verifier after the previous edge
  was fixed, without finding a new product defect.
- The verification diff or task graph is growing faster than the production
  implementation.
- A subagent times out or aborts during a correction after the core behavior is
  already green.
- The operator asks whether the process is looping or questions its value.

At that checkpoint, preserve the working tree, stop spawning implementer/reviewer
pairs, and report product behavior already delivered, verification work remaining,
repeated root causes, launches used, elapsed time, and the smallest closeout path.
Ask once for approval to perform that closeout. Do not begin it under the original
autonomous authorization.

After approval:

1. Preserve the working tree and stop spawning implementer/reviewer pairs for
   each correction.
2. The orchestrator inspects the actual diff and latest evidence directly.
3. Fix only concrete blockers to the already documented required checks; do not
   add new harness layers or expand acceptance criteria.
4. Consolidate documentation and packaging cleanup in their existing downstream
   task.
5. Run one final bounded suite and deterministic static gate; do not launch another OCR review.
6. Report residual risks honestly rather than restarting the review loop.

This escape hatch does not waive acceptance criteria, independent reviews already
completed, or required safety checks. It changes who performs closeout and caps
new verification machinery. Resume delegated Ralph only for a genuinely new
product defect, architecture change, or user-requested independent final review.

## Phase 5: Completion

1. Run every broader verification command deferred by the task plans, then run
   the full test suite in the worktree. Any failure is filed to bd as a task
   (`discovered-from` the epic), then route back to Phase 4 -- always tracked,
   never a silent loop. If the command or expected signal was inadequate rather
   than the implementation, route to Phase 3 as a PLAN GAP.
2. Run lint and any project-wide build, typecheck, static analysis, or end-to-end
   command named by the plans; surface errors before the summary.
3. Present a grounded summary: tasks closed (bd), design record (ADR link), exact
   verification commands and results, final test count, and lint status. Clearly
   separate automated evidence from any manual checks. List every deviation
   recorded in the bd task notes, or `None`.
4. PR is **draft-first**: draft the PR body (it includes the in-repo ADR, so
   reviewers see the rationale, and 1-3 "surprising decisions" bullets drawn
   from the deviation notes, or `None`), present it, and create it only after the user
   approves the words. Open the PR on the feature branch; never merge to
   main/dev in conversation.
5. Close all bd tasks under the epic.

**Exit:** suite green, lint clean, summary presented, PR created or declined, bd
epic closed.

## Escalation policy

Ralph proceeds without approval requests for routine phase completion, sensible implementation choices, passing checks, and review findings that can be resolved
within the approved scope. Record those decisions and their rationale in the
progress report or task record.

Escalate with one focused question only when:

- requirements or acceptance criteria are genuinely ambiguous;
- a consequential design or architecture choice has no safe repository-grounded
  default;
- implementation needs a material scope, ownership, dependency, schema, or
  public-interface change not in the approved plan;
- a plan gap changes the requirement or architecture rather than merely fixing
  the task breakdown or verification procedure;
- a destructive, irreversible, externally visible, attributed, deployment, push,
  merge, release, or PR action is ready to happen;
- the bounded OCR/spec-review rules require a user choice, such as accepting
  incomplete coverage or residual blocking risk; or
- the circuit breaker or convergence escape hatch trips.

When escalating, report the delivered behavior, passing checks, exact unresolved
finding, review stages used, elapsed time, and the smallest bounded decision.
A progress update is not an approval request.
