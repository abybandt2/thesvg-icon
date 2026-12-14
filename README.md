# theSVG Icons Skill

An agent-agnostic skill for using the complete [theSVG](https://thesvg.org) catalog in frontend projects: brand logos, flags, cryptocurrency, blockchain, cloud, developer, and UI icons.

The skill instructions are intentionally in English for reliable use across Claude Code, OpenAI Codex, Gemini CLI, Cursor, Windsurf, Copilot CLI, and other Agent Skills-compatible tools. A Russian guide is available in [README.ru.md](README.ru.md).

## Install

Clone this repository, then run the installer from its root:

```bash
git clone https://github.com/<owner>/thesvg-icons-skill.git
cd thesvg-icons-skill
```

Install for one runtime:

```bash
python3 install.py --target codex
python3 install.py --target claude
python3 install.py --target agents
```

Install for all supported user-level locations:

```bash
python3 install.py --target all
```

The destinations are:

| Runtime | User-level directory |
| --- | --- |
| OpenAI Codex | `~/.codex/skills/thesvg-icons` |
| Claude Code | `~/.claude/skills/thesvg-icons` |
| Other Agent Skills tools | `~/.agents/skills/thesvg-icons` |

For a project-local installation, pass the project root:

```bash
python3 install.py --target claude --root /path/to/project
```

Existing installations are protected. Add `--force` when updating this skill intentionally.

## Use

Ask the agent to use `$thesvg-icons` or mention theSVG icons in the task. The skill chooses the package for the existing stack, searches the catalog, selects a variant, and verifies the integration.

Examples:

```text
Use $thesvg-icons to add Bitcoin, Ethereum, and Solana logos to this React project.
```

```text
Use theSVG icons and add the GitHub logo as a local SVG asset in this Vue project.
```

## Supported integrations

| Stack | Package |
| --- | --- |
| React / Next.js | `@thesvg/react` |
| Vue 3 | `@thesvg/vue` |
| Svelte | `@thesvg/svelte` |
| React Native | `@thesvg/react-native` |
| Raw SVG data | `thesvg` |
| UI icons | `@thesvg/ui-react`, `@thesvg/ui-vue`, or `@thesvg/ui-svelte` |

The package exposes the full catalog while individual imports keep bundles tree-shakeable. For plain HTML, use the CDN URL documented in the skill.

## Repository contents

- `SKILL.md` — canonical English instructions consumed by agents.
- `README.md` — English documentation.
- `README.ru.md` — Russian documentation.
- `install.py` — safe installer for Codex, Claude Code, and generic Agent Skills paths.
- `agents/openai.yaml` — optional Codex UI metadata.

## License

The skill files and installer are released under the [MIT License](LICENSE). theSVG logos remain subject to their owners' trademarks and usage guidelines.
