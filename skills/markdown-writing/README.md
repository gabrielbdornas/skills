# Markdown writing

Write, edit, and review Markdown documents, READMEs, notes, and issue bodies with clear prose and consistent formatting.
This skill preserves project conventions, quoted material, and renderer-specific syntax.

## Install

Install this skill for Claude Code and Codex with the optional Skills CLI:

```bash
npx skills add gabrielbdornas/skills --skill markdown-writing --global --agent claude-code codex
```

At the `Installation method` prompt, select `Symlink (Recommended)` with the arrow keys and press Enter to share one installed copy.
The collection's shared installation guide covers local development links and other registration choices.
This skill's instructions require no runtime packages.

## Use

Ask your agent to use `markdown-writing` to review a README, write documentation, or prepare an issue body.
In Codex, explicitly invoke `$markdown-writing`.
In Claude Code, explicitly invoke `/markdown-writing`.
An installed skill still needs a compatible agent application to discover and load it.

Example requests:

-   Use markdown-writing to review README.md and report issues without editing it.
-   Use markdown-writing to write a GitHub issue body from these requirements.
-   Use markdown-writing to improve the headings and lists in this document while preserving quotations.

The skill applies project instructions before its own defaults.
It does not authorize edits to protected captures or derived documents.

## Instructions and references

-   [Agent instructions](SKILL.md) define the writing and review workflow.
-   [Rendering guidance](references/rendering.md) covers GitHub, Obsidian, navigation, and links.
-   [Optional tooling](references/tooling.md) explains Markdownlint, EditorConfig, Prettier, hooks, and CI.
-   [Validation](references/validation.md) documents maintainer checks and editorial scenarios.

## Optional Markdownlint checks

Markdownlint is an optional checker, not a dependency of the skill.
The agent uses existing project checks when available.
Otherwise it can perform an editorial review and disclose that automated linting did not run.
Invoking this skill does not install tools or enable hooks.

The bundled document and fragment configurations live in `assets/`.
Read the tooling reference before adopting them in a project.
Passing a linter does not prove that prose, sentence boundaries, or rendering are correct.
