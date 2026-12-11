# Skills

Reusable skills for AI coding agents, maintained by Gabriel Braico Dornas.
Each folder in `skills/` is an independent skill using the [Agent Skills format](https://agentskills.io/specification).

## Available skills

| Skill | Purpose | Runtime requirements |
| --- | --- | --- |
| [markdown-writing](skills/markdown-writing/SKILL.md) | Write and review Markdown with clear prose, explicit formatting rules, and renderer awareness | None for the instructions |

Markdownlint is an optional checker, not a dependency of the skill.
Installing a skill does not install tools, modify project configuration, or enable hooks.

## Install and use

Install from GitHub with the optional Skills CLI:

```bash
npx skills add gabrielbdornas/skills --skill markdown-writing --global --agent claude-code codex
```

Choose the symlink installation method to share one installed copy between clients.
For development, link directly to a local checkout so edits take effect without reinstalling.
Follow [the installation guide](docs/installation.md) for both methods, updates, and installing the whole collection.

Ask your agent to use `markdown-writing` to review a README, write documentation, or prepare an issue body.
The skill applies project instructions before its own defaults.
An installed skill still needs a compatible client to discover and load it.

## How the collection is organized

```text
skills/
├── AGENTS.md
├── README.md
├── LICENSE
├── docs/
│   ├── installation.md
│   └── validation.md
├── skills/
│   └── markdown-writing/
│       ├── SKILL.md
│       ├── references/
│       │   ├── rendering.md
│       │   └── tooling.md
│       └── assets/
│           ├── document.markdownlint.jsonc
│           └── fragment.markdownlint.jsonc
└── tests/
    └── test_markdownlint.py
```

`SKILL.md` contains the discovery metadata and the instructions loaded when the skill is used.
References explain conditional details.
Assets are files users can adopt deliberately.
Add scripts only when a skill needs executable behavior.

## Portability

Keep common instructions independent of providers, model names, and client-specific tool APIs.
Keep client-specific installation and hook configuration outside the shared skill entrypoint.
Support means the client can discover the skill and provide the capabilities it needs.
It does not mean every model or hosted chat application can load a local directory.

The installation guide distinguishes path validation from actual client invocation tests.
Do not advertise a client as tested until both have been checked.

## Development and sharing

See [validation](docs/validation.md) for the automated checks and editorial scenarios.
No package manager installation is needed to read or use this collection.

The source is published at [gabrielbdornas/skills](https://github.com/gabrielbdornas/skills).
Share a repository URL and the name of the desired skill.
Use release tags for reproducible installations once releases exist.
Do not publish captured conversations, private vault content, credentials, or machine-specific settings.

Original content is available under the [MIT license](LICENSE).
External guides are linked as sources and retain their own licenses.
