# Dependency upgrade

Move dependencies to new versions in batches that can each be verified and reverted. `skill://dependency-upgrade` defines the method. This playbook sets scope, handoffs, and completion evidence.

Shared rules: [contract](contract.md). References: [preparation](references/preparation.md), [evidence](references/evidence.md), [process handling](references/process-handling.md), [tracking](references/tracking.md). Load a principle when it applies:

- [Sequence verifiable units](principles/sequence-verifiable-units.md)
- [Fix root causes](principles/fix-root-causes.md)
- [Migrate callers then delete legacy APIs](principles/migrate-callers-then-delete-legacy-apis.md)
- [Prove it works](principles/prove-it-works.md)

## Trigger

A request to bump packages or fix a dependency vulnerability, or to move a major version or language runtime. A question about whether to upgrade is an [investigation](investigation.md).

## Prepare

1. Load `skill://dependency-upgrade`.
2. Fix the scope to one of these:
   - the packages the user listed
   - an advisory
   - a hygiene pass

   A narrow request does not authorize upgrading everything.
3. Resolve the package manager, lockfile, manifests, version pins (including tool-version files and CI), and the repository's build, test, lint, and run commands. Use `uv` for Python.
4. Check the tree state. Keep unrelated changes out of the upgrade.

## Steps

1. Take inventory and capture advisories without changing files.
2. Classify each candidate by type, size of bump, risk, and use in the repository. Read release notes and migration guides for majors.
3. Present the batch plan in the skill's risk order and take the user's adjustments.
4. Apply a batch with the package manager. Do not hand-edit a lockfile.
5. Verify the batch as the skill requires: build, tests, lint, diagnostics, and a smoke run of any runnable surface. Exercise behavior that the upgraded package provides.
6. Fix breakage at its cause and migrate callers to the new interface. Do not add shims or silence errors to pass.
7. Commit each batch with `skill://conventional-commits` when the task authorizes commits. Keep each major bump separate.
8. Verify the final combined state after the last edit.

## Conditions

- A major migration is large: defer it with a stated pin reason and a next step, or take it on a separate branch after the user agrees.
- A check fails before the upgrade: record the baseline and do not attribute it to the bump.
- A full suite in the skill conflicts with an active check limit: surface the conflict before running or skipping it.
- A resolver needs a force flag or ignored peer warnings: stop and report the incompatibility.
- An advisory has no fix available: state the exposure and the mitigation options.

## Done when

The report lists upgraded versions by batch, checks run with results, deferred and pinned packages with reasons, advisory status, and unverified behavior.

## Permissions

The upgrade request covers manifests, lockfiles, and required call sites. Installing global tools, pushing, opening a pull request, merging, and deploying need their own authorization.
