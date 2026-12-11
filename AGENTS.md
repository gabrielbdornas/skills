# Repository instructions

## Purpose

This repository stores independently installable Agent Skills.
Keep common skill instructions usable by multiple clients.
Document client-specific integrations separately.
Keep domain-specific behavior, formatting rules, tool configuration, and validation procedures with the skill they belong to.
Do not promote one skill's conventions into requirements for the whole collection.

## Documentation ownership

-   Root `README.md`: collection overview, skill catalog, installation choices, compatibility, and license.
-   Root `AGENTS.md`: contributor requirements and collection-wide authoring policies.
-   `docs/installation.md`: shared installation and client registration procedures using a selected skill name.
-   `docs/validation.md`: general review principles and an index of individual validation procedures.
-   `skills/<name>/README.md`: human-facing purpose, usage, dependencies, and navigation for that skill.
-   `skills/<name>/SKILL.md`: agent-facing discovery metadata and operational instructions.
-   Each skill's supporting folders: its references, scripts, assets, tests, and validation evidence as needed.

Keep named skills in root catalogs and navigation links rather than using one as the default subject of collection instructions.
Keep individually installed skills self-contained, with no required resources outside their own folder.

## Authoring

-   Keep each skill in `skills/<name>/` with a matching YAML `name` and a useful `description` in `SKILL.md`.
-   State operational rules explicitly instead of relying on an unexplained external convention.
-   Use relative links for bundled resources.
-   Keep tests and domain-specific validation procedures inside the skill they exercise.
-   Read references only when the current task needs them.
-   Respect the user's requested scope, file ownership, and existing project conventions.

## Dependencies and setup

Keep collection-wide policies in the root README and tool-specific requirements in the relevant skill's instructions or references.
When creating or updating a skill, document which tools are required and which are optional.
Tell the agent to reuse existing tools before proposing an installation.
If a required tool is missing, explain why it is needed and ask before installing it unless the user has already authorized that installation.
Do not request the same authorization again.
Keep optional tools optional and continue work that does not depend on them.
Installing or invoking a skill alone does not authorize installing dependencies, changing project or client configuration, or registering hooks.
Carry out setup changes when they are within the user's authorized task.

## Verification

Validate the changed skill's metadata, bundled resource links, and relevant behavior.
Follow that skill's documented validation procedure and run checks appropriate to the change.
Do not require another skill's tooling or test suite for unrelated changes.
Report what was checked, what was skipped, and any remaining limitations.
Distinguish installation and filesystem checks from live client invocation before claiming compatibility.

## Publishing

Do not publish private source material, credentials, or machine-specific settings with a skill.
Preserve licensing and source attribution for bundled third-party material.

## Git

Leave changes unstaged and uncommitted until Gabriel approves a commit.
Do not create releases or publish the repository without authorization.
