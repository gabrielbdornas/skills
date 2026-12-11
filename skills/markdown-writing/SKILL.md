---
name: markdown-writing
description: Write, edit, and review Markdown documents, READMEs, notes, and issue bodies using clear prose and consistent formatting. Apply project rules and preserve quoted material and renderer-specific syntax.
license: MIT
---

# Markdown writing

Produce readable Markdown source and useful rendered documents.
Apply these defaults where the user and project have not established another convention.

## Before writing

Read the applicable project instructions and existing formatting configuration.
Identify the target renderer and whether the output is a complete document or a fragment.
Respect file ownership and editing permissions.
Ask about unresolved contradictions that would materially change the result.

Preserve quotations, transcripts, captured originals, code, and structured data.
Do not restyle an entire repository when the request concerns a limited edit.
For renderer-specific decisions, read [rendering guidance](references/rendering.md).

## Prose

Write short, direct sentences.
Put each prose sentence on its own source line.
Do not wrap prose to a character limit.
Separate paragraphs with one blank line.
Tables, code, structured data, and verbatim material are exempt from the sentence-line rule.

Preserve proper names, acronyms, identifiers, and the document's language.
Do not lowercase text mechanically.

Do not join prose clauses with em dashes, en dashes, spaced hyphens, or semicolons.
Use a comma when grammatically appropriate, or split the sentence.
Preserve legitimate hyphenated words.

Avoid stock introductions, inflated claims, repetitive conclusions, and unnecessary lists.
These prose rules do not alter literal examples or quoted material.

## Document structure

For a complete document, use one H1 title after any YAML frontmatter.
Do not add a redundant title to an issue body or document fragment.

Use ATX headings with a space after the hash marks.
Use sentence case while preserving proper names.
Omit terminal punctuation from headings.
Keep headings descriptive and distinct.
Do not skip heading levels.
Use H3 when it makes a real subsection easier to find.

Leave a blank line around headings, lists, tables, and fenced code blocks.
Do not use standalone bold text as a substitute for a section heading.

Prefer the renderer's outline for navigation.
Add an inline TOC only when it materially helps.
Use `[TOC]` only when the target renderer supports it.

## Lists

Use unordered lists for parallel items and numbered lists for sequences.
Use hyphens for unordered lists.
Write ordered lists with explicit increasing numbers starting at 1, except for deliberate continuations.

Use spaces rather than tabs for indentation.
Pad ordinary list markers so text starts four columns after the current nesting level.
Use three spaces after `-`, two after `1.`, and one after `10.`.
Indent nested lists four spaces.
Align continuation paragraphs and fenced code blocks with the parent item's text.
For markers too wide for four columns, use one separating space and align their continuation content accordingly.

```markdown
-   Parent item.
    A second sentence in the same item.

    -   Nested item.

1.  First step.
2.  Second step.
```

Keep additional sentences in the same item on separate, properly indented lines.
Use periods for complete sentences.
Short labels do not need terminal punctuation.

## Code and emphasis

Use fenced code blocks with a language identifier.
Use `text` for plain output.
Use a longer fence when the example contains shorter fences.
Indent a code block correctly when it belongs to a list item.

Use inline code for literal commands, identifiers, filenames, and example URLs.
Use descriptive links when the reader should open an actual destination.

Use `**bold**` and `*italics*` sparingly.

## Links and images

Use descriptive link text.
Prefer ordinary Markdown links for documents shared across renderers.
Preserve established Obsidian wikilinks in vault content.

Use reference links when a long or repeated destination makes source text harder to read.
Place definitions at the end of the first section that uses them.
Place definitions shared across sections at the document's end.

Keep citations near the claims they support.
Use `See also` for useful additional reading.
Do not create an empty `See also` section containing only invisible definitions.

Use images when they communicate more clearly than prose.
Provide meaningful alternative text.

## Tables and whitespace

Use tables for comparisons and structured lookup.
Use lists when there is no useful relationship between columns.
Include a table header and surrounding blank lines.

Remove unintended trailing whitespace.
Preserve intentional line breaks when changing their syntax.
End authored files with one newline character and no extra blank lines.

## Review and validation

Review the changed content for meaning, sentence boundaries, and rendering.
Check links and nested structures.
Run the project's existing Markdown checks when available.
Do not present a passing linter as proof that the prose or rendering is correct.

Read [tooling guidance](references/tooling.md) when configuring linting or automation.
Do not install hooks or change project tooling merely because this skill was invoked.

Report what was checked, any checks not run, and remaining limitations.
