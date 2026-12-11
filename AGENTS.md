# Repository instructions

## Purpose

This repository stores independently installable Agent Skills.
Keep common skill instructions usable by multiple clients.
Document client-specific integrations separately.

## Authoring

-   Keep each skill in `skills/<name>/` with a matching YAML `name` and a useful `description` in `SKILL.md`.
-   State operational rules explicitly instead of relying on a named external style guide.
-   Use relative links for bundled resources.
-   Read references only when the current task needs them.
-   Preserve user scope, local file ownership, original quotations, and existing project conventions.
-   Do not install tools, register hooks, or change client settings as a side effect of invoking a writing skill.
-   Use sentence case, preserve proper names, and write one prose sentence per source line without character-count wrapping.
-   Do not join prose clauses with em dashes, en dashes, spaced hyphens, or semicolons.

## Verification

Follow `docs/validation.md` when changing the Markdown skill or its configurations.
Keep optional tooling optional.
Report skipped checks and distinguish filesystem wiring from live client invocation.

## Git

Leave changes unstaged and uncommitted until Gabriel approves a commit.
Do not create releases or publish the repository without authorization.
