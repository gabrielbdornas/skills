# Shared installation

## Install from GitHub

For colleagues and other machines, the optional [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) provides source tracking and update commands.
It requires Node.js, independently of the skill's own runtime requirements.
Choose a skill name from the [catalog](../README.md#available-skills).
Replace `your-skill-name` below with that name.
The following commands reuse the shell variable `skill_name`.

```bash
skill_name=your-skill-name
npx skills add gabrielbdornas/skills --skill "$skill_name" --global --agent claude-code codex
```

Choose the symlink method to share one installed copy across the selected clients.
Use `--skill '*'` to select the whole collection.
Avoid `--copy` when shared files are desired.
Check the installer's summary because unsupported symlinks can require copies.

Check and apply updates deliberately:

```bash
npx skills check
npx skills update "$skill_name" --global
```

This downloads local files from GitHub, not a live connection read on every invocation.
Keep changes in the source repository rather than editing an installer-managed copy.
Do not run this over an existing development link without first reviewing and removing only that registration.

## Use a local checkout for development

One checkout can serve several local clients.
The client-specific directories contain links to a shared skill path, not independent copies.

```text
Your checkout/skills/<skill-name>/
    ↑
~/.agents/skills/<skill-name>
    ↑
~/.claude/skills/<skill-name>
~/.codex/skills/<skill-name>
```

Keep the checkout in a stable location.
Editing or updating it changes the instructions seen by every linked client.
Move it only if you also update the shared link.

## Get the source

Clone the published repository or use an existing local checkout:

```bash
git clone https://github.com/gabrielbdornas/skills.git
cd skills
```

Choose a reviewed release tag when one is available.
Run the installation commands below from the checkout root.
No remote repository or release is required for local use.

## Install one skill on Linux

These commands use GNU `ln -T` to refuse an existing destination instead of accidentally creating a link inside it.
They do not overwrite existing files or links.
Replace `your-skill-name` with a name from the catalog before running the block.

```bash
(
set -eu
skills_repo="$(pwd -P)"
skill_name=your-skill-name
test -f "$skills_repo/skills/$skill_name/SKILL.md"
mkdir -p "$HOME/.agents/skills" "$HOME/.claude/skills" "$HOME/.codex/skills"
ln -sT "$skills_repo/skills/$skill_name" "$HOME/.agents/skills/$skill_name"
ln -sT "$HOME/.agents/skills/$skill_name" "$HOME/.claude/skills/$skill_name"
ln -sT "$HOME/.agents/skills/$skill_name" "$HOME/.codex/skills/$skill_name"
)
```

Run this only after reviewing the checkout.
If a destination already exists, inspect it before proceeding.
An existing link to this same target requires no action.
Do not add force flags to replace a different skill silently.

The shared registration path is `~/.agents/skills/<name>/`.
It is a stable link to the canonical files in this checkout.

## Install the whole collection

Repeat the one-skill procedure for each directory under `skills/` that contains `SKILL.md`.
Select the desired clients for each skill.
Avoid installing every skill automatically just because one was requested.

## Verify the links and invocation

With `skill_name` set to the installed skill name, these commands should print the same resolved directory:

```bash
readlink -f "$HOME/.agents/skills/$skill_name"
readlink -f "$HOME/.claude/skills/$skill_name"
readlink -f "$HOME/.codex/skills/$skill_name"
```

Start a fresh session so the client can discover the new skill.
Use the selected skill's usage instructions and the client's invocation mechanism.
Choose a small task from that skill's validation scenarios and limit its permitted side effects.
Verify that the client loads the intended installed files and follows the skill's instructions.

Resolving links only proves filesystem wiring.
It does not prove that a client discovered or invoked the skill.
Record live test results with the selected skill, following the [validation guidance](validation.md).

## Update or remove

Review local modifications before updating the checkout.
Use Git to compare the current revision with the intended release.
Update only when those changes are understood.
Every linked client sees the updated files after its next load.

To remove a skill from a client, first verify that its registration is a symbolic link, then remove that link only.
Remove the shared registration only when no remaining clients need it.
Keep the checkout if you still want the source.
Do not recursively delete directories as an uninstall shortcut.

## Other clients and operating systems

The common `SKILL.md` format is portable, but discovery paths and optional extensions belong to the client.
Consult the target client's current documentation before registering a skill.
Use the same shared directory where local-directory skills and symbolic links are supported.

Hosted applications may require an upload or another package format.
Such an upload is a separate deployment that will not follow local symbolic links or automatically receive updates.
Do not promise one local installation for every LLM provider or every hosted product.

The commands above target Linux, including Omarchy.
macOS and Windows users must adapt the symbolic-link commands and account for filesystem permissions.
Each skill documents its own platform requirements.

Keep credentials, client settings, trust decisions, and hook registrations outside the shared skill folder.
These shared installation procedures register no hooks and grant no tool permissions.

## See also

-   [Agent Skills specification](https://agentskills.io/specification)
-   [Codex skills](https://learn.chatgpt.com/docs/build-skills)
-   [Claude Code skills](https://code.claude.com/docs/en/skills)
