<div align="center">

# Claude Code Atlas

**Which plugins, skills and MCP servers should *this* project install — and which should it skip?**

An evidence-based catalog of Claude Code add-ons with a verdict, cost and source for every entry,
a decision framework, starter kits for common projects, and a plugin that applies all of it for you.

[![validate](https://github.com/NeGitNeGel/claude-code-atlas/actions/workflows/validate.yml/badge.svg)](https://github.com/NeGitNeGel/claude-code-atlas/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Machine-readable](https://img.shields.io/badge/catalog-YAML-orange.svg)](catalog/catalog.yaml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/NeGitNeGel/claude-code-atlas/badge)](https://scorecard.dev/viewer/?uri=github.com/NeGitNeGel/claude-code-atlas)

<!-- atlas:count -->
**218 tools** · last reviewed **2026-12-26**
<!-- /stack-atlas:count -->

[Türkçe](README.tr.md)

</div>

---

## Why this exists

There are thousands of skills and MCP servers, and most lists rank them by stars. Stars measure attention, not fit. Install the wrong ones and you pay for it on every turn: tool definitions crowding the context window, hooks running on every call, two rule sets fighting over the same job, files rewritten without asking.

The atlas answers a narrower question: **for the project in front of you, what is worth its cost?**

- **Every entry has a verdict** — `core`, `recommended`, `situational`, `cherry-pick`, `avoid` — and the condition that triggers it.
- **Every cost is visible** — context cost, what it writes to, whether it is paid, whether it needs your own machine or a GPU.
- **Every claim has a source** — the repository, the vendor's docs, and independent tests where they exist.
- **Conflicts are explicit** — one design system, one video engine, one methodology pack per project.

## Quick start

### Let Claude choose (recommended)

```text
/plugin marketplace add NeGitNeGel/claude-code-atlas
/plugin install stack-atlas@claude-code-atlas
/stack-atlas:bootstrap
```

`bootstrap` reads your project, starts from the closest starter kit, searches for anything newer than the catalog, scores every candidate, shows you a plan with the cost and maker of each tool, and records the decisions in `ATLAS.md`. Later, `/stack-atlas:audit` finds what to remove.

### Or pick a starter kit yourself

<!-- atlas:kits -->
| Kit | For |
| --- | --- |
| [Web app or SaaS](docs/starter-kits.md#web-app-or-saas) | A React/Next.js (or similar) app with a backend and a UI. |
| [Landing page or marketing site](docs/starter-kits.md#landing-page-or-marketing-site) | A single conversion-focused site that has to look distinctive. |
| [Mobile app (Expo / React Native)](docs/starter-kits.md#mobile-app-expo--react-native) | One codebase for iOS and Android. |
| [Game in Godot](docs/starter-kits.md#game-in-godot) | 2D or 3D game in Godot 4. |
| [Game in Unity](docs/starter-kits.md#game-in-unity) | Unity project with the editor running locally. |
| [Game in Unreal Engine 5](docs/starter-kits.md#game-in-unreal-engine-5) | Unreal project with the editor running locally. |
| [Browser game](docs/starter-kits.md#browser-game) | A game that runs in the browser (three.js or Phaser). |
| [Short-form video channel](docs/starter-kits.md#short-form-video-channel) | Reels, Shorts and TikToks from your own footage. |
| [Explainer or launch video](docs/starter-kits.md#explainer-or-launch-video) | Animated product or explainer videos made from code. |
| [Shopify store](docs/starter-kits.md#shopify-store) | A Shopify store, theme or app. |
| [Data analysis and reporting](docs/starter-kits.md#data-analysis-and-reporting) | Questions answered from data, delivered as reports or decks. |
| [Business automation](docs/starter-kits.md#business-automation) | Connecting SaaS apps and running recurring jobs. |
| [Joining an existing codebase](docs/starter-kits.md#joining-an-existing-codebase) | Understanding and safely changing code you did not write. |
<!-- /stack-atlas:kits -->

### Or browse by category

<!-- atlas:categories -->
| Category | Tools | Start with |
| --- | --- | --- |
| [Essentials for any project](docs/catalog/essentials.md) | 17 | find-skills, claude-code-setup, Superpowers |
| [Token efficiency and output style](docs/catalog/token-efficiency.md) | 9 | — |
| [Code intelligence (language servers, codebase graphs)](docs/catalog/code-intelligence.md) | 6 | Context7, Language server plugins (11 languages) |
| [Code review, security and repo workflow](docs/catalog/code-quality.md) | 19 | security-guidance, Superpowers, code-review |
| [Web apps, backends and deployment](docs/catalog/web.md) | 30 | Playwright, Vercel agent-skills, Web Quality Skills |
| [Databases](docs/catalog/databases.md) | 9 | Supabase agent skills, Neon skills, MongoDB skills |
| [Cloud, infrastructure and observability](docs/catalog/cloud.md) | 10 | AWS Agent Toolkit, Azure skills, HashiCorp skills |
| [Languages and frameworks](docs/catalog/languages.md) | 9 | Angular skills, Vue skills, Svelte plugin |
| [UI design and front-end craft](docs/catalog/ui-design.md) | 27 | Impeccable, frontend-design, Vercel agent-skills |
| [Web animation and motion](docs/catalog/motion.md) | 12 | GSAP skills (official), HyperFrames, pixelfx |
| [Video production and editing](docs/catalog/video.md) | 16 | HyperFrames, Remotion, ffmpeg-skill |
| [Voice, music and sound](docs/catalog/audio.md) | 9 | ffmpeg-skill, ElevenLabs, LiveKit skills |
| [Image generation and graphic design](docs/catalog/image.md) | 4 | — |
| [3D modelling and assets](docs/catalog/3d.md) | 13 | Blender MCP, threejs-game-skills |
| [Game development](docs/catalog/game-dev.md) | 30 | awesome-gamedev-agent-skills, Godot AI, MCP for Unity (CoplayDev) |
| [Mobile apps](docs/catalog/mobile.md) | 12 | Expo, react-native-skills (Vercel), app-store-review |
| [E-commerce](docs/catalog/ecommerce.md) | 4 | Shopify AI Toolkit |
| [Data analysis and documents](docs/catalog/data.md) | 10 | data (Anthropic), document-skills (docx, pptx, xlsx, pdf), ClickHouse skills |
| [AI and machine-learning engineering](docs/catalog/ai-engineering.md) | 7 | claude-api, Hugging Face skills, LangChain skills |
| [Automation and integrations](docs/catalog/automation.md) | 7 | — |
| [Marketing, SEO and social](docs/catalog/marketing.md) | 7 | Marketing (Anthropic) |
| [Business functions (sales, finance, legal, product, support)](docs/catalog/business.md) | 5 | Knowledge-work plugins (Anthropic) |
| [Web research and scraping](docs/catalog/research.md) | 7 | Playwright, Firecrawl |
| [Science and academic research](docs/catalog/science.md) | 5 | Manim skills |
| [Writing, notes and documentation](docs/catalog/writing.md) | 5 | Obsidian skills |
| [Large collections (cherry-pick only)](docs/catalog/collections.md) | 11 | — |
| [Libraries and engines (project dependencies)](docs/catalog/libraries.md) | 14 | — |
<!-- /stack-atlas:categories -->

## What the evidence says

A few findings that change what you should install:

- **Token-saving tools often save less than they claim.** An independent test of RTK found it **+7.6 % more expensive** at low effort and no different at high effort. Ponytail cut cost by **10.3 %** in the same kind of test, against an advertised 20 %. Caveman shortens prose but adds ~1–1.5k input tokens per turn. [Details](docs/catalog/token-efficiency.md)
- **Design skills overlap.** Impeccable, Hallmark, taste-skill and unslop-anything all fight "AI-looking" UI with different rules. Install one. [Details](docs/catalog/ui-design.md)
- **Vendors ship their own tools now.** Epic (Unreal), Shopify, Expo, GreenSock, HeyGen, Remotion and ElevenLabs all maintain official Claude integrations. Prefer them over community copies.
- **Templates are not add-ons.** Claude Code Game Studios (42k★) and godogen create a whole project; adding them to an existing one breaks it.
- **Some popular tools cannot run where you work.** Ponytail does not run in cloud sessions; TRELLIS.2 needs a 24 GB NVIDIA GPU; engine MCPs need the editor open on your machine.

## Do not install (by default)

<!-- atlas:avoid -->
| Tool | Why not |
| --- | --- |
| Agent Reach | Any account you care about. Its login channels copy site sessions from Chrome into an automated background browser, and its own README warns that platforms may restrict accounts used this way. Use last30days, Exa or Firecrawl, and yt-dlp for transcripts. |
| better-godot-mcp | Godot AI is available — larger, more complete, actively released. |
| Caveman | Adds ~1–1.5k input tokens per turn to save output tokens, and replies get harder to read. |
| dsh-game-studio | Built for DeepSeek Harness; it does not run in Claude Code. |
| MotionClone | Its launcher expects a Codex login and PowerShell; not packaged for Claude Code. |
| OhMyGame | A separate desktop app, not a Claude Code add-on. |
| RTK (Rust Token Killer) | Measured +7.6% cost at low effort and no gain at high effort; Claude Code's Read and Grep tools bypass it. |
| taste-skill | Same job as Impeccable or Hallmark with conflicting rules — install one design skill. |
| TRELLIS.2 | No 24 GB NVIDIA GPU — use fal or Blender instead. |
| unslop-anything | Impeccable's audit and polish commands already cover this. |
<!-- /stack-atlas:avoid -->

## How verdicts are decided

Each tool passes four gates (fit, legitimacy, provenance, no duplicate) and is scored 0–2 on six criteria: **benefit, context cost, file impact, break risk, trust, requirements**. 10–12 installs, 7–9 installs if it does the core job, 4–6 asks you first, 0–3 is dropped. Anything paid, anything that writes settings or hooks, and anything that needs your machine always asks first.

Read the full rules: **[docs/decision-framework.md](docs/decision-framework.md)**.

## For agents and tool builders

The whole catalog is one YAML file with a documented schema — point any agent at it:

```text
Read https://raw.githubusercontent.com/NeGitNeGel/claude-code-atlas/main/catalog/catalog.yaml
and https://raw.githubusercontent.com/NeGitNeGel/claude-code-atlas/main/docs/decision-framework.md,
then propose the add-ons this project needs, with the cost of each, before installing anything.
```

- Schema: [docs/schema.md](docs/schema.md)
- How entries are researched and how far to trust them: [docs/methodology.md](docs/methodology.md)

## Repository layout

```text
catalog/catalog.yaml     the single source of truth (edit this)
catalog/kits.yaml        starter kits
docs/catalog/*.md        generated category pages
docs/starter-kits.md     generated kit page
docs/decision-framework.md
plugins/stack-atlas/     the Claude Code plugin (bootstrap + audit skills)
scripts/validate.py      schema, conflict and link checks
scripts/build.py         regenerates every page from the YAML
```

## Contributing

Corrections with evidence are the most valuable contribution. See [CONTRIBUTING.md](CONTRIBUTING.md) — edit the YAML, run the two scripts, open a PR. Use the issue forms to suggest a tool or report an outdated entry.

New here? Start with a [good first issue](https://github.com/NeGitNeGel/claude-code-atlas/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) — each one is a small, self-contained change with step-by-step instructions.

## Disclaimer

Independent project; not affiliated with Anthropic or any vendor listed. Not a security audit — read what you install. Star counts are dated snapshots.

## License

[MIT](LICENSE)
