---
name: thesvg-icons
description: Use when adding, installing, searching, or replacing theSVG brand logos, flags, or SVG UI icons in a frontend project.
---

# theSVG Icons

Use the official theSVG packages or CDN so a project can access the full catalog without cloning the repository.

## Workflow

1. Inspect the project files and lockfile to identify the framework and package manager. Preserve the existing package manager (`npm`, `pnpm`, `yarn`, or `bun`).
2. Install only the package matching the project:

   | Project | Package |
   | --- | --- |
   | React / Next.js | `@thesvg/react` |
   | Vue 3 | `@thesvg/vue` |
   | Svelte | `@thesvg/svelte` |
   | React Native | `@thesvg/react-native` |
   | raw SVG data | `thesvg` |
   | UI icons such as Bell | `@thesvg/ui-react`, `@thesvg/ui-vue`, or `@thesvg/ui-svelte` |

   Framework packages contain the complete catalog (8,000+ brand icons and flags) and are tree-shakeable. Install the package with the detected package manager; do not install every framework package.
3. Find the icon slug at `https://thesvg.org` or with `npx @thesvg/cli search "query"`. Convert slugs to component names only for barrel imports: `visual-studio-code` becomes `VisualStudioCode`; digit-starting slugs receive an `I` prefix.
4. Prefer individual imports when bundle size matters:

   ```tsx
   import Github from '@thesvg/react/github';
   import VisualStudioCode from '@thesvg/react/visual-studio-code';

   <Github width={24} height={24} aria-label="GitHub" />
   <VisualStudioCode variant="mono" width={24} height={24} aria-hidden="true" />
   ```

   Named imports from `@thesvg/react` are also valid and convenient. Variants are per-icon typed; use `default`, `mono`, `light`, `dark`, `wordmark`, `wordmarkLight`, or `wordmarkDark` only when available.
5. For actual SVG files rather than components, run `npx @thesvg/cli add <slug>` from the project root. For plain HTML or a quick prototype, use `https://thesvg.org/icons/<slug>/default.svg`.
6. Verify the result with the project's existing typecheck, build, or test command and confirm the imported icon renders. Add an accessible label for meaningful icons; use `aria-hidden="true"` for decorative ones.

## Cross-agent compatibility

This is a standard, agent-agnostic `SKILL.md`. Claude Code, Codex, Gemini CLI, Cursor, Windsurf, Copilot CLI, and other Agent Skills-compatible tools can load it from their own skills directory. Do not assume Codex-only tools, UI features, or commands when applying this skill. The optional `agents/openai.yaml` file is only metadata for Codex and is not required by other agents.

## Important boundaries

- Do not clone `glincker/thesvg` for normal application use. Clone it only for contributing or self-hosting.
- Do not claim that every icon has every variant; `default` is guaranteed, other variants are not.
- Do not replace an existing icon system unless the user explicitly requests migration.
- Keep brand names and logos subject to their owners' trademark and usage guidelines.

Authoritative references: [theSVG install](https://github.com/glincker/thesvg/blob/main/docs/install.md), [usage](https://github.com/glincker/thesvg/blob/main/docs/usage.md), and [CDN/API](https://github.com/glincker/thesvg/blob/main/docs/cdn-api.md).
