# Rendering guidance

Read this reference when choosing syntax for a particular destination or reviewing rendering differences.

## Portable Markdown

Use ordinary Markdown headings, links, lists, and fenced code blocks as the baseline.
Do not assume that `[TOC]`, wikilinks, callouts, embedded HTML, or custom anchors behave identically everywhere.
Preserve project-specific syntax when editing an existing document.

Use relative links for files in a repository so links follow the checkout or branch.
Use absolute web links for external destinations.
Do not remove URL parameters unless their purpose is known and the destination remains equivalent.

## GitHub and Obsidian

GitHub provides an outline for Markdown files with headings.
Obsidian has an Outline core plugin.
Prefer these for ordinary notes and READMEs before adding a duplicate inline TOC.

GitHub issue and comment fields treat source line breaks differently from repository Markdown files.
One sentence per source line can therefore appear as separate rendered lines in an issue.
Keep the sentence-line convention unless the user or project chooses otherwise, and preview the actual destination.

Preserve Obsidian properties, wikilinks, embeds, and existing callouts when working in a vault.
Do not export those extensions to GitHub and claim identical behavior.
Use standard links or destination-specific syntax when an export is requested.
Never rewrite raw captures or derived pages without their owning workflow's authority.

## Contents and stable section links

Use an inline TOC when readers need navigation within the document and the host outline is insufficient.
Place it after a short introduction.
Use ordinary section links for a portable manual TOC and verify the anchors in the target renderer.
Do not inject the Gitiles `[TOC]` directive into an unsupported renderer.

An automatic anchor usually derives from its heading.
Renaming `## Installation` can break links to `#installation`.
For a published section with existing external links, preserve a supported explicit anchor or retain the heading.
Do not add HTML anchors to every personal note by default.

## Reference links and further reading

Reference definitions are invisible in rendered output.
They store destinations, not a visible bibliography.
This example reuses one destination without moving the evidence away from the claim:

```markdown
Read the [Markdown guide][markdown-guide] for the formatting conventions.

## See also

-   [Markdown guide][markdown-guide]

[markdown-guide]: https://google.github.io/styleguide/docguide/style.html
```

A visible `See also` entry is optional if the same resource is already sufficiently discoverable in the text.
Keep definitions near first use, except when several sections share them.
Keep source attribution distinct from additional reading.

## Source material

These links explain the syntax and the tradeoffs behind the chosen conventions.
The skill deliberately uses sentence lines instead of Google's character-count wrapping.

-   [Google Markdown style guide](https://google.github.io/styleguide/docguide/style.html)
-   [Google capitalization guidance](https://developers.google.com/style/capitalization)
-   [Gitiles Markdown and TOC extension](https://gerrit.googlesource.com/gitiles/+/HEAD/Documentation/markdown.md)
-   [GitHub formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
-   [Obsidian basic syntax](https://help.obsidian.md/syntax)
-   [Obsidian Outline](https://help.obsidian.md/plugins/outline)
