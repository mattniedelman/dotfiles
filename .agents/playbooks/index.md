# Playbook index

Pick entries by the request in front of you. Skip playbooks for a trivial task.
Read only the event references it triggers from this library. Playbooks do not
grant permission. [The shared contract](contract.md) defines authority and
applies to every entry.

## Event triggers

These apply to small tasks and delegated workers as much as to full playbooks.
Read a page when its event first occurs, once per session.

| Before or when | Read |
|---|---|
| Writing or editing any file or prose | [Preparation](references/preparation.md) |
| File searches, credential handling, or Python package work | [Preparation](references/preparation.md) |
| Debugging, changing configuration or a service, or claiming a result | [Evidence](references/evidence.md) |
| Waits, long jobs, service control, or a process that exited unexpectedly | [Process handling](references/process-handling.md) |
| Choosing between tools, libraries, designs, or approaches | [Comparisons](references/comparisons.md) |
| Working in a repository that uses Beads, delegating, or deleting scratch files | [Tracking](references/tracking.md) |
| Unclear authority, Git work, publishing, delegating, or reporting to the user | [Shared contract](contract.md) |

When you delegate, list the paths under `~/.agents/playbooks/` for the pages the
worker's slice needs. A worker reads them on the same events.

## Task playbooks

| Request | Playbook |
|---|---|
| Create or change a skill | [Authoring a skill](authoring-a-skill.md) |
| Continue unattended toward a stated exit condition | [Autonomous run](autonomous-run.md) |
| Build an authorized queue of pull requests to merge-ready | [Autopilot full](autopilot-full.md); [integration](shipping.md) follows current policy |
| Take a queue of pull requests to verified, without merging | [Autopilot stack](autopilot-stack.md) |
| Watch a pull request, its review threads, or its CI | [Babysit](babysit.md) |
| Fix a defect | [Bug fix](bug-fix.md) |
| Measure how a prompt, skill, or agent change affects behavior | [Eval](eval.md) |
| Add or change behavior | [Feature](feature.md) |
| Improve one measurable value over repeated attempts | [Hillclimb](hillclimb.md) |
| Explain how or why something works, or recommend without changing it | [Investigation](investigation.md) |
| Plan work that spans several phases or pull requests | [Multi-phase plan](multi-phase-plan.md) |
| Prepare or open a pull request | [Opening a PR](opening-a-pr.md) |
| Stop now and leave a resumable state | [Pause safely](pause-safely.md) |
| Diagnose or fix slowness or resource use | [Performance issue](perf-issue.md) |
| Build a throwaway artifact to settle a design decision | [Prototype](prototype.md) |
| Change structure and keep behavior | [Refactoring](refactoring.md) |
| Diagnose a live process | [Runtime forensics](runtime-forensics.md) |
| Resume work from an earlier session or agent | [Session pickup](session-pickup.md) |
| Land verified pull requests with merge authority | [Land pull requests](shipping.md) |
| Diagnose from a captured trace, profile, or dump | [Trace forensics](trace-forensics.md) |
| Match a user interface to a visual baseline | [Visual parity](visual-parity.md) |
| Remove stale worktrees or reclaim their disk space | [Worktree cleanup](worktree-cleanup.md) |
| Write or restructure documentation | [Documentation](documentation.md) |
| Upgrade or patch dependencies | [Dependency upgrade](dependency-upgrade.md) |
| Change configuration or a running service | [Configuration or service change](configuration-service-change.md) |
| Review a diff, plan, or artifact without editing it | [Read-only review](read-only-review.md) |

A label such as `autopilot` or `shipping` in a request selects a procedure and
widens no permission. If no entry fits, work from the event triggers and the
applicable skills.

## Principles

[The principle index](principles/index.md) lists engineering judgment guides.
Open a leaf when a playbook links it or its condition matches the decision in
front of you.
