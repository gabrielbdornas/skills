# Optional tooling

Read this reference when the user asks about linting, formatting, or automation.
Installing or invoking this skill does not install any of these tools.

## What each component does

| Component | Responsibility | Example |
| --- | --- | --- |
| EditorConfig | Gives compatible editors basic text settings | Spaces, line endings, final newline |
| Markdownlint | Checks Markdown structure and style | Heading hierarchy, list numbering, blank lines |
| Prettier | Rewrites formatting into its supported layout | Spacing and indentation |
| Git hook | Runs a command at a Git event | Check before a commit |
| Husky | Helps install and manage Git hooks | Versioned hook setup |
| lint-staged | Selects staged files and runs configured commands | Check only the Markdown in the next commit |
| CI | Runs checks on a remote build service | Validate a pull request |

EditorConfig does not understand Markdown headings.
Markdownlint does not decide whether a sentence is natural or a claim is correct.
A hook is a trigger, not a checker.

## Start with an explicit check

Use existing project tooling first.
If no checker is available, perform an editorial review and report that automated linting was not run.
Do not install tools just to avoid reporting that limitation.

The optional configuration was validated with `markdownlint-cli2` version `0.24.2`.
Projects that choose to adopt it should pin their chosen version and commit their dependency lockfile.
Check the tool's Node.js requirements when installing it.

For a project that has deliberately installed Markdownlint CLI2, run the local binary from that project's root.
Set `skill_dir` to the installed skill path:

```bash
skill_dir="$HOME/.agents/skills/markdown-writing"
./node_modules/.bin/markdownlint-cli2 --config "$skill_dir/assets/document.markdownlint.jsonc" README.md docs/guide.md
```

Use `fragment.markdownlint.jsonc` for issue bodies or other fragments without a document title.
It inherits the document configuration and disables only the first-line H1 requirement.
Keep both files together if copying them to another project.
Existing project configuration may override the supplied baseline, so inspect the project's configuration before interpreting the results.

The asset is a starting point for authorized adoption, not a reason to replace an existing configuration.
Check explicitly selected files rather than a broad vault glob.

## What the configuration checks

The baseline enables a selected set of mechanical rules and leaves other rules disabled.
It checks heading hierarchy and style, duplicate headings, one H1, spacing, fences, alt text, sequential numbering, and four-space indentation for nested unordered lists.
It accepts long prose lines and frontmatter followed by a real H1.

`MD030` is disabled because fixed marker-spacing counts cannot express padding that changes between `1.` and `10.`.
Review marker padding and ordered-list nesting explicitly.
The unordered indentation rule does not cover every mixed-list nesting case.

Do not claim automatic enforcement of sentence boundaries, proper-name capitalization, source accuracy, or natural prose.
Do not split sentences using a simple period-based expression.
Examples such as `Dr. Silva`, `3.14`, URLs, and Portuguese abbreviations need context.

## Prettier and intentional breaks

If the project uses Prettier for Markdown, `proseWrap: "preserve"` retains existing source wrapping.
It does not create one sentence per line.
`proseWrap: "never"` merges paragraph lines and does not implement this skill's sentence-line rule.

Prettier can also choose a different list layout.
Test the combination before adopting both tools, and reconcile conflicting conventions rather than alternating fixers.
For an established project, follow its explicit conventions or ask about a material conflict.

The baseline rejects trailing spaces, including the two-space hard-break syntax.
When an authored document needs an intentional break, use a supported alternative such as a trailing backslash and verify rendering.
Never strip meaningful whitespace from a protected original or code sample.

## Hooks and CI

Begin with a manual check.
Add CI when the project wants a repeatable shared gate.
Neither step requires an agent-specific hook.

If the user later wants commit-time checking, a useful setup is:

```text
git commit
    ↓
pre-commit hook managed by Husky
    ↓
lint-staged selects staged Markdown
    ↓
Markdownlint checks the selected files
    ↓
Git continues or reports the failed check
```

Staged-file selection avoids checking unrelated old files during a small commit.
It adds little value before commit-time checking is wanted.
Start with check-only commands, not automatic rewriting or staging.
If enabling fixes later, test partially staged files and verify that unstaged edits remain outside the commit.

Native `.git/hooks` files are local.
Versioned hook files and a setup mechanism make a shared hook configuration reproducible.
Local hooks can be bypassed, so use a required CI status check when the team needs an enforced merge gate.

Agent lifecycle hooks are a separate integration.
Claude Code supports hook declarations in local skills.
Codex documents hooks through client configuration and plugin packaging.
Do not put provider-specific hook metadata into this shared entrypoint.
Any future adapter should invoke the same checker and respect the project's write boundaries.

## See also

-   [EditorConfig](https://editorconfig.org/)
-   [Markdownlint rules](https://github.com/DavidAnson/markdownlint/blob/main/doc/Rules.md)
-   [Markdownlint CLI2](https://github.com/DavidAnson/markdownlint-cli2)
-   [Prettier prose wrapping](https://prettier.io/docs/options#prose-wrap)
-   [Husky](https://typicode.github.io/husky/)
-   [lint-staged](https://github.com/lint-staged/lint-staged)
-   [Claude Code skills](https://code.claude.com/docs/en/skills)
-   [Codex hooks](https://learn.chatgpt.com/docs/hooks)
