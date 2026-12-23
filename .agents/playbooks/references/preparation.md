# Preparation

Use before writing or editing, and before searching, handling credentials, or
managing packages. [The shared contract](../contract.md) defines authority.

## Resolve the target

1. Identify the actual files or systems the request names. Resolve symlinks and
   edit the real file, in the repository that tracks it.
2. Read the repository's instruction files and the effective lint, format, and
   type-check configuration for those paths.
3. Find which rule selectors match each target. A file name or directory can
   select extra styles. Read the matching sections and the rule definitions that
   apply to your content.
4. Load the authoring skill for the artifact type from the skill catalog.

## Write

- Load `skill://writing-whip` once per session and check all prose against it
  before sending: chat replies, commit messages, documentation, code comments,
  PR and issue text, and Inbox messages. Checks required by the harness or the
  instruction files, and commentary requested for a walkthrough, take precedence
  over its restrictions.
- Fix what a lint rule intends. Do not disguise the flagged condition, and do
  not suppress a rule or lower a threshold to pass.
- Give delegates the same targets, skills, lint configuration, and rule
  definitions before they write.

## Find things

- Predict where something is from documentation, `--help`, and naming
  conventions, then go there.
- Use the built-in search tools and scope each search to one known directory.
  Never scan `/`, `~`, or `$HOME` recursively. Git repositories are under
  `~/projects/<org>/<repo>`.
- When the user mentions their notes, that means Basic Memory notes in
  `~/basic-memory`. Use the Basic Memory tools (`bm_search`, `bm_read`,
  `bm_write`, `bm_edit`). Do not write the files directly.

## Secrets and packages

- Report credential presence, key names, status, or an approved allowlist of
  non-secret fields. Never print credential files or whole environments. A pipe
  through a redactor is not enough when unknown fields can hold credentials.
- Use `uv` for all Python package management.

## Related principles

- [Guard the context window](../principles/guard-the-context-window.md) for
  large inputs.
- [Encode lessons in structure](../principles/encode-lessons-in-structure.md)
  when the same mistake repeats. Structural checks add to lint preparation and
  do not replace it.
