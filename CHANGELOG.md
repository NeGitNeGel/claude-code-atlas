# Changelog

## 1.0.0 — 2026-12-17

- First public release: 109 tools in 20 categories, each with a verdict, context cost, file impact, requirements and evidence.
- Decision framework: hard gates, six-criterion score, conflict rules, discovery protocol.
- 13 starter kits.
- `stack-atlas` Claude Code plugin with `bootstrap` and `audit` skills.
- Generator, validator and CI (schema check, generated-pages check, weekly link check).

## 1.0.1 — 2026-12-17

- Plugin renamed `atlas` → `stack-atlas` (the old name belongs to an existing directory connector).
- Plugin icon added.
- The catalog bundled inside the plugin no longer carries install commands; the skill sends Claude to each tool's own install instructions.

## 1.0.2 — 2026-12-17

- Plugin manifest now links the privacy policy (`PRIVACY.md`), support page (Issues) and documentation.
- `PRIVACY.md` added: the plugin collects no data.
- `SECURITY.md` added, pointing to GitHub's private vulnerability reporting.
- Social preview image added at `.github/social-preview.png`.
- Weekly link check no longer depends on a label that may not exist.

## 1.1.0 — 2026-12-22

**Catalog**

- Catalog: added 78 tools after a GitHub-wide scan (194 in total) — official skills from vendors such as AWS, Microsoft, Google, Android, Trail of Bits, Cloudflare, Hugging Face, MongoDB, Redis, HashiCorp and Grafana, plus selected community skills. Each repository was cloned to check its licence, skills, hooks and README, and searched for risky patterns such as hidden instructions and credential access; plugin, marketplace and skill names in install commands were checked against its files. No third-party code was run, so this is not a security audit.
- Six new categories: databases; cloud, infrastructure and observability; languages and frameworks; AI engineering; science; writing.
- Catalog: added claude-mem (persistent memory), Headroom (context-compression proxy) and task-observer (skill-improvement skill), all `situational`.
- Catalog: added UI Craft and theme-factory (UI design), doc-coauthoring (documents) and the marketingskills collection (copywriting, marketing-psychology, schema). UI Craft is listed as a conflict of the other anti-slop design skills.

**Plugin**

- The bootstrap and audit skills search the catalog instead of reading it whole.
- Starter kits: new optional additions for web apps, landing pages and mobile apps.

**Fixes**

- Removed four dead evidence links (#21).
- Fixed: five design entries had a second `conflicts` key that silently dropped their older conflicts. The validator now rejects duplicate keys.
- The validator checks the format of dated star counts (#18, by @atom2558).

**Repository**

- `@claude` workflow for the maintainer, and `CLAUDE.md` with repository conventions.
- `CODE_OF_CONDUCT.md` added.
- Workflows run with least-privilege tokens and actions pinned to commit SHAs.
- OpenSSF Scorecard workflow and badge.
- Dependabot keeps GitHub Actions up to date (monthly, grouped).
- `CODEOWNERS` requests the maintainer's review on every pull request.

## 1.1.1 — 2026-12-22

- `bootstrap` no longer installs third-party tools. It presents the plan with source links and the user installs; outside pages are read only as reference. Required by the Claude plugin directory's policy.
- `audit` no longer opens user-level settings files.
- Catalog notes no longer name files in the home directory or environment variables; the validator rejects them.

## 1.1.2 — 2026-12-22

- Catalog notes are plain descriptions: shell commands and secret file names were removed, and the validator rejects them.

## 1.2.0 — 2026-12-22

- The plugin now carries a plain-worded copy of the catalog, without install steps, commands, web addresses or names of settings, credentials, hooks and agent files, as the Claude plugin directory requires. Warnings about cost, data use and automatic behaviour are kept in plain words (`catalog/plugin-wording.yaml`).
- Source links and evidence are on each tool's Atlas page; `bootstrap` and `audit` name the tool, its maker and that page.
- `audit` lists what is active from the session and the user instead of running commands, and leaves removals to the user.
- The validator checks every plugin file for the wording the directory refuses.

## 1.2.1 — 2026-12-22

- Bundled catalog: reworded the remaining phrases that read as setup steps or match a package manager's name, such as "UV" in a 3D-modelling description. The check now ignores letter case.

## 1.3.0 — 2026-12-25

- Catalog: added video-shotcraft, Lemo-Opuscar, Manim skills, Manim Community and librosa. The explainer-video kit offers the first four as optional additions where they fit.
- Blender MCP's source link follows the repository's new name.
- Catalog: added Google Cloud's SpannerCG.
- Catalog: added ten game development libraries and apps, from Jolt Physics to The Forge (210 tools). The Godot kit offers Terrain3D, Voxel Tools and Material Maker where they fit.
- Catalog: added the official shadcn/ui skill (211 tools). The web app kit offers it when the interface uses shadcn/ui.
- Catalog: added Unslop (heydamir), Claude HUD, session-report, Codex for Claude Code, Elephant-Goldfish Model and Understand Anything, all `situational`, and Agent Reach as `avoid` (218 tools).
- Catalog: verified Craft Anything and moved it from the unverified list to a `situational` entry (219 tools, #3).
- Catalog: added Co-op Anything, ply2d (sprite-stacking), rea-games and OpenGame (nexu-io), all `situational` (223 tools). The browser-game kit offers ply2d for pixel-art objects that must rotate.
- Catalog: added flare-redact, `situational` (224 tools). The web app kit offers it when the app logs customer data or sends it to an AI provider.
- Catalog: added Blender-anything, Bob (bndrwe) and C++ 3D Styles, all `situational` (227 tools).
- Catalog: added Agency Agents, `cherry-pick` (228 tools).
- Catalog: added Wicked Engine and FastNoise Lite (230 tools). The browser-game kit offers FastNoise Lite for procedurally generated worlds.
