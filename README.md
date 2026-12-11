# Skills

Reusable skills for AI coding agents, maintained by Gabriel Braico Dornas.
Each folder in `skills/` is an independent skill using the [Agent Skills format](https://agentskills.io/specification).

## Available skills

| Skill | Purpose | Runtime requirements |
| --- | --- | --- |
| [markdown-writing](skills/markdown-writing/README.md) | Write and review Markdown with clear prose, explicit formatting rules, and renderer awareness | None for the instructions |

## Install and use

Choose a skill from the catalog and follow its usage instructions.
Skills respect applicable project instructions and require a compatible agent application to discover and load them.

The [installation guide](docs/installation.md) explains two approaches:

-   Install selected skills from GitHub with the optional Skills CLI and update them deliberately.
-   Link to a local checkout for development, sharing the same files across agent applications.

You can install one skill or the whole collection.
Registration paths may differ even when agent applications share the same skill files.

## Dependencies and setup

Each skill documents its required and optional tools in its own instructions.
Installing a skill makes its instructions and bundled resources available to the agent.
It does not automatically install those tools, change project configuration, or enable hooks.

Skills use existing tools when available.
If a required tool is missing, the agent explains what is needed and asks before installing it, unless the user has already authorized that installation.
Optional tools remain optional and do not block work that can proceed without them.

## How the collection is organized

```text
skills/
├── AGENTS.md
├── README.md
├── LICENSE
├── docs/
│   ├── installation.md
│   └── validation.md
└── skills/
    └── <skill-name>/
        ├── README.md
        ├── SKILL.md
        └── supporting resources as needed
```

Each skill's README explains its use to people.
`SKILL.md` contains the discovery metadata and instructions for the agent.
References, scripts, assets, and tests belong with the skill when needed.

## Compatibility

Skills share a common format while agent applications control discovery, invocation, permissions, and available tools.
A local installation does not make a skill available to every model or hosted application.
The [validation guide](docs/validation.md) explains the difference between installation checks and demonstrated application compatibility.

## Contributing and sharing

See [repository instructions](AGENTS.md) for contributor requirements and [validation](docs/validation.md) for the review process and links to individual skill checks.
No package manager installation is needed to read this collection.
Runtime requirements depend on the selected skill.

The source is published at [gabrielbdornas/skills](https://github.com/gabrielbdornas/skills).
Share the repository URL and the name of the desired skill.
Release tags can identify a reviewed version once releases exist.

Original content is available under the [MIT license](LICENSE).
External guides are linked as sources and retain their own licenses.
