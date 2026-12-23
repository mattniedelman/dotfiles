# Build the lever

Use for non-trivial edits, migrations, analyses, or checks, including one-off work. A tool that does or proves the job leaves something a reviewer can rerun. Skip it for trivial work, such as a couple of obvious edits. See the [library contract](../contract.md) and [preparation](../references/preparation.md).

## Procedure

1. Look for an existing tool first and use it when it does the job:
   - a repository script
   - a codemod or linter rule
   - an AST search and rewrite
   - a simple command
2. For a new helper, follow skill://writing-tools.
3. Do the first unit by hand. Then build the smallest tool that does or proves the job, and never a framework.
4. Prove the tool by rerunning it on the first unit. Make it safe to rerun (see [make operations idempotent](make-operations-idempotent.md)).
5. Keep the tool when the work continues past the session, and commit it only under the task's commit authority.

## Comparison tools

- Seed one known-bad change for each output the tool claims to compare, and confirm that it reports each mismatch.
- If required input is missing, the tool must refuse or report the result as inconclusive. It never reports a match.
- Keep these controls with the experiment and rerun them before trusting its results.

## Delegated work

Prefer a deterministic tool to spawning many agents. When delegation is allowed and useful, write the recipe, verification contract, and limits in one shared brief or skill that delegates read and don't edit.

## Evidence

When you claim this approach, point to the artifact (script, codemod, generator, rule, or shared brief) or the existing tool and its command. See [evidence](../references/evidence.md).
