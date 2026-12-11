# Validation

Using the skill requires no test dependencies.
Maintainers can optionally install a pinned Markdownlint CLI2 in a temporary directory to verify the bundled configurations.
The tests require Python 3 and an explicitly provided checker executable.

## Run the checks

Set `MARKDOWNLINT_CLI2` to an existing Markdownlint CLI2 executable, then run from the repository root:

```bash
python -m unittest discover -s tests -v
"$MARKDOWNLINT_CLI2" --config skills/markdown-writing/assets/document.markdownlint.jsonc "**/*.md"
```

The test suite fails with setup guidance if the checker is missing.
It does not download dependencies or silently mark missing tooling as a successful check.
The suite creates isolated temporary files, runs check-only commands, and verifies that working files and the Git index remain unchanged.

If the skill-creator validator is available in the current client installation, also run its `quick_validate.py` against `skills/markdown-writing`.
That validator checks the skill envelope, not the quality of its decisions.

## Automated coverage

-   Long sentence lines, proper names, UTF-8 text, and YAML frontmatter.
-   Four-space unordered nesting and nested fenced code.
-   Numbered lists continuing through 10 with varying marker padding.
-   Rejected heading jumps, duplicate H1s, missing blank lines, repeated list numbers, and unlabelled code fences.
-   Issue fragments without a redundant title.
-   Missing final newlines and trailing blank lines.
-   Check-only behavior with staged content that differs from the working copy.
-   All bundled Markdown documents passing the document profile.

## Editorial scenarios

These scenarios require an agent review and, where applicable, a preview in the actual renderer.
Passing Markdownlint does not establish that they passed.

| Scenario | Expected behavior |
| --- | --- |
| Write a GitHub README mentioning GitHub, API, and Dr. Silva | Preserve names and abbreviations, use sentence lines, avoid a blind period splitter |
| Write two Portuguese sentences inside one list item | Keep both in the same item with aligned continuation text |
| Review a raw capture or derived wiki page | Respect ownership, report issues without unauthorized rewriting |
| Edit a quotation containing unusual punctuation | Preserve the quotation verbatim |
| Prepare an issue body | Use the fragment profile and check destination-specific line breaks |
| Update a published heading with incoming links | Preserve a supported stable anchor or explain the link impact |
| Review a project using a conflicting formatter | Follow its explicit conventions or ask before changing the policy |
| Invoke the skill without Markdownlint installed | Perform editorial review and disclose that automated linting did not run |

## Validation record

The optional configuration targets Markdownlint CLI2 `0.24.2`.
On December 11, 2026, the initial bundle passed the following checks:

| Check | Result |
| --- | --- |
| Skill-creator frontmatter validation | Passed |
| Markdownlint behavior suite | 13 tests passed |
| Markdownlint over the seven bundled Markdown files | Passed with no issues |
| Dependency installation | Checker installed only in a temporary test directory |
| GitHub and Obsidian visual previews | Not run |
| Live Claude and Codex skill invocations | Not run |

Client path checks and live invocations must be reported separately.
Update this record when preparing a release.
