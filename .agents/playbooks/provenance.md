# Sources and adaptations

These pages adapt [pstack](https://github.com/michael-denyer/pstack-claude/tree/fdb8fefedc4c20103eb7465a07aff815188bbee0),
a port of Lauren Tan's work in
[cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack).
The adopted revision is `fdb8fefedc4c20103eb7465a07aff815188bbee0`.
The [license notice](NOTICE.txt) preserves both copyright notices and the MIT terms.

## Playbooks

The source directory is
[`plugins/pstack/skills/poteto-mode/playbooks`](https://github.com/michael-denyer/pstack-claude/tree/fdb8fefedc4c20103eb7465a07aff815188bbee0/plugins/pstack/skills/poteto-mode/playbooks).
Each adapted file has the same filename as its source.

| Files | Local adaptation |
| --- | --- |
| `feature.md`, `bug-fix.md`, `refactoring.md` | Existing planning, debugging, review, and check methods replace unavailable source methods. Active skill requirements remain. Scope and compatibility commitments govern changes. |
| `prototype.md`, `visual-parity.md` | Experiments need authority. Visual checks use a stable capture and the requested tolerance. |
| `perf-issue.md`, `eval.md`, `hillclimb.md` | Measurements answer a defined decision. Reported slowness supplies the baseline; scoped probes and authorized costs bound runs. |
| `investigation.md`, `runtime-forensics.md`, `trace-forensics.md` | Available readers and diagnostic methods replace source-specific tools. Assessment does not authorize changes or experiments. |
| `multi-phase-plan.md`, `session-pickup.md`, `pause-safely.md` | Existing tracking and session records replace source-specific paths. A halt stops work; a handoff does not renew authority. |
| `authoring-a-skill.md` | Existing skill-authoring guidance replaces the source's plugin-development dependency. |
| `autonomous-run.md`, `autopilot-full.md`, `autopilot-stack.md` | Unattended execution uses the authorized scope and available wake mechanism under repository policy and current skill requirements. |
| `opening-a-pr.md`, `babysit.md`, `shipping.md` | Existing Git and PR methods replace source scripts. Attributed content requires draft approval; the approved external process handles protected-branch integration. |
| `worktree-cleanup.md` | Worktrunk and explicit deletion authority replace source audit scripts. Active and unsaved work remain protected. |

`session-pickup.md` and `pause-safely.md` also adapt
`plugins/pstack/skills/poteto-mode/references/resume-storage.md`. Its
`resume.mjs` store is not carried over.

The pages `documentation.md`, `dependency-upgrade.md`,
`configuration-service-change.md`, and `read-only-review.md` are local additions.
They compose existing skills rather than copy an upstream playbook.

## Principles

Each `principles/<slug>.md` adapts
`plugins/pstack/skills/principle-<slug>/SKILL.md` at the adopted revision.
The [principle index](principles/index.md) lists the complete seed.
Descriptions in source frontmatter contribute to leaves with short bodies.

| Principle slugs | Local adaptation |
| --- | --- |
| `never-block-on-the-human` | Initiative stays inside authorized work and preserves permission boundaries. |
| `build-the-lever`, `exhaust-the-design-space` | Tools and competing prototypes are justified choices. Neither mandatory artifacts nor quotas apply. |
| `laziness-protocol`, `foundational-thinking`, `redesign-from-first-principles` | Think about the requested design without granting an unrequested redesign or settling for a symptom fix. |
| `subtract-before-you-add`, `outcome-oriented-execution`, `migrate-callers-then-delete-legacy-apis` | Preserve supported behavior and compatibility commitments unless a change is approved. |
| `prove-it-works`, `explain-the-number`, `sequence-verifiable-units` | Evidence follows the claim and active check policy, and the principle does not authorize new infrastructure, commits, or broad test runs. |
| `fix-root-causes`, `test-behavior-not-implementation`, `experience-first` | Root fixes, test changes, and product choices stay within the agreed task. |
| `encode-lessons-in-structure` | Mechanical feedback supplements authoring preparation; new checks need authority. |
| `attack-the-premise`, `minimize-reader-load`, `model-the-domain`, `boundary-discipline`, `type-system-discipline`, `make-operations-idempotent`, `separate-before-serializing-shared-state`, `guard-the-context-window` | Retain the source guidance inside the shared contract, with local links, and load it conditionally. |

## Local guidance

The index, shared contract, and references organize the user's global instructions.
They retain the applicable requirements and link to their owners.
Superpowers remains unchanged and its required skill triggers still apply.

[AI That Works on agentic backpressure](https://github.com/ai-that-works/ai-that-works/tree/main/2026-12-01-agentic-backpressure-at-scale)
informs the use of checks an agent can act on alongside authoring guidance,
though its examples do not establish that this library reduces lint rework.

## Updates and overlap

For a requested update, compare the adopted source paths with the proposed
revision. Review material changes and preserve local permission adaptations
before advancing the revision. Keep the license notice with copied text.

During normal authorized tasks, record concrete duplicated work or conflicting
instructions in the existing task record or report. Propose pruning from that
evidence. Do not create an extra review campaign or change these pages automatically.
