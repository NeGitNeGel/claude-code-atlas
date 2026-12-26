# Starter kits

<sub>Generated from `catalog/kits.yaml`. The smallest set that covers each project type — add more only when the project needs it.</sub>

## Web app or SaaS

A React/Next.js (or similar) app with a backend and a UI.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **security-guidance** — Checks Claude's diffs for common vulnerability patterns.
- **Context7** — Injects current, version-specific library documentation so the model stops inventing APIs.
- **Language server plugins (11 languages)** — Go-to-definition, references and live type errors for TypeScript, Python, Go, Rust, C/C++, C#, Java, Kotlin, Lua, PHP and Swift.
- **Impeccable** — Builds on Anthropic's frontend-design with 24 commands (shape, critique, audit, polish…) and anti-pattern detection.
- **Playwright** — Drives a real browser — navigate, click, fill forms, screenshot, assert.
- **code-review** — Parallel review agents over a change set before commit.

**Add only if:**

- Backend is Supabase, Firebase or deploys to Vercel/Cloudflare → Supabase, Firebase, Vercel, Cloudflare MCP servers
- It takes payments → Stripe
- It is built with React or Next.js → Vercel agent-skills
- The interface uses shadcn/ui, for example a dashboard or admin panel → shadcn/ui skill
- The schema and queries are Postgres → Supabase agent skills
- It is public and must load fast and be accessible → Web Quality Skills
- It logs customer data or sends it to an AI provider → flare-redact
- You want planned, test-driven work on a long project → Superpowers

**Skip:** Caveman, RTK (Rust Token Killer), taste-skill, unslop-anything

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
/plugin install security-guidance@claude-plugins-official
/plugin install context7@claude-plugins-official
# or: claude mcp add --scope user context7 -- npx -y @upstash/context7-mcp
/plugin install typescript-lsp@claude-plugins-official
# others: pyright-lsp, gopls-lsp, rust-analyzer-lsp, clangd-lsp, csharp-lsp, jdtls-lsp, kotlin-lsp, lua-lsp, php-lsp, swift-lsp
/plugin marketplace add pbakaus/impeccable
/plugin install impeccable@impeccable
/plugin install playwright@claude-plugins-official
# or: claude mcp add playwright npx @playwright/mcp@latest
/plugin install code-review@claude-plugins-official
```

</details>

## Landing page or marketing site

A single conversion-focused site that has to look distinctive.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **Impeccable** — Builds on Anthropic's frontend-design with 24 commands (shape, critique, audit, polish…) and anti-pattern detection.
- **Playwright** — Drives a real browser — navigate, click, fill forms, screenshot, assert.

**Add only if:**

- It animates with GSAP → GSAP skills (official), Emil Kowalski skills
- The story is told by scrolling → Scrolltide AI Studio
- You need ready React components → 21st MCP (formerly Magic MCP)
- Search traffic and load speed matter → Web Quality Skills

**Skip:** frontend-design, Hallmark, taste-skill

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
/plugin marketplace add pbakaus/impeccable
/plugin install impeccable@impeccable
/plugin install playwright@claude-plugins-official
# or: claude mcp add playwright npx @playwright/mcp@latest
```

</details>

## Mobile app (Expo / React Native)

One codebase for iOS and Android.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **security-guidance** — Checks Claude's diffs for common vulnerability patterns.
- **Expo** — Expo skills and the Expo MCP in one install — build, upgrade, web-to-native, native modules, EAS build/update/submit.
- **react-native-skills (Vercel)** — React Native best practices.
- **Language server plugins (11 languages)** — Go-to-definition, references and live type errors for TypeScript, Python, Go, Rust, C/C++, C#, Java, Kotlin, Lua, PHP and Swift.
- **Impeccable** — Builds on Anthropic's frontend-design with 24 commands (shape, critique, audit, polish…) and anti-pattern detection.

**Add only if:**

- Shipping to the App Store → app-store-review
- Store listing and keywords need work → ASO skills
- Upgrading React Native or adding it to a native app → Callstack React Native skills
- Native iOS work on a Mac → XcodeBuildMCP
- Backend is Firebase or Supabase → Firebase, Supabase

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
/plugin install security-guidance@claude-plugins-official
/plugin install expo@claude-plugins-official
# local device features: npx expo install expo-mcp --dev, then EXPO_UNSTABLE_MCP_SERVER=1 npx expo start
npx skills add vercel-labs/agent-skills
/plugin install typescript-lsp@claude-plugins-official
# others: pyright-lsp, gopls-lsp, rust-analyzer-lsp, clangd-lsp, csharp-lsp, jdtls-lsp, kotlin-lsp, lua-lsp, php-lsp, swift-lsp
/plugin marketplace add pbakaus/impeccable
/plugin install impeccable@impeccable
```

</details>

## Game in Godot

2D or 3D game in Godot 4.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **awesome-gamedev-agent-skills** — 79 skills for 12 engines plus a router that loads only the relevant ones.
- **Godot AI** — MCP server and editor plugin for a live Godot editor — 46 tools for scenes, nodes, scripts, signals, UI, animation.

**Add only if:**

- Pixel-art or 2D effects → pixelfx
- Large outdoor 3D ground → Terrain3D
- Diggable or destructible voxel terrain → Voxel Tools for Godot
- Procedural materials → Material Maker
- Custom 3D assets → Blender MCP, blender-skills
- Music and sound → ElevenLabs, ACE-Step 1.5

**Skip:** better-godot-mcp, OhMyGame, dsh-game-studio

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
# add its marketplace, then install router + one engine bundle (not the full gamedev bundle)
npx skills add gamedev-skills/awesome-gamedev-agent-skills
# put a release in addons/godot_ai/, enable it in Project Settings → Plugins, press Configure next to Claude Code
```

</details>

## Game in Unity

Unity project with the editor running locally.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **awesome-gamedev-agent-skills** — 79 skills for 12 engines plus a router that loads only the relevant ones.
- **MCP for Unity (CoplayDev)** — Assets, scenes, scripts and editor automation in Unity.
- **Language server plugins (11 languages)** — Go-to-definition, references and live type errors for TypeScript, Python, Go, Rust, C/C++, C#, Java, Kotlin, Lua, PHP and Swift.

**Add only if:**

- Custom 3D assets → Blender MCP, blender-skills
- Speaking characters → ElevenLabs

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
# add its marketplace, then install router + one engine bundle (not the full gamedev bundle)
npx skills add gamedev-skills/awesome-gamedev-agent-skills
# install the Unity package, then configure Claude Code from its window
/plugin install typescript-lsp@claude-plugins-official
# others: pyright-lsp, gopls-lsp, rust-analyzer-lsp, clangd-lsp, csharp-lsp, jdtls-lsp, kotlin-lsp, lua-lsp, php-lsp, swift-lsp
```

</details>

## Game in Unreal Engine 5

Unreal project with the editor running locally.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **awesome-gamedev-agent-skills** — 79 skills for 12 engines plus a router that loads only the relevant ones.
- **Unreal Engine skills (Epic, official)** — Workflows for driving the Unreal Editor over MCP, plus a SessionStart hook that detects Unreal projects.
- **Language server plugins (11 languages)** — Go-to-definition, references and live type errors for TypeScript, Python, Go, Rust, C/C++, C#, Java, Kotlin, Lua, PHP and Swift.

**Add only if:**

- Custom 3D assets → Blender MCP, blender-skills
- Lip-synced 3D characters → NVIDIA Audio2Face-3D, ElevenLabs

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
# add its marketplace, then install router + one engine bundle (not the full gamedev bundle)
npx skills add gamedev-skills/awesome-gamedev-agent-skills
/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official
/plugin install typescript-lsp@claude-plugins-official
# others: pyright-lsp, gopls-lsp, rust-analyzer-lsp, clangd-lsp, csharp-lsp, jdtls-lsp, kotlin-lsp, lua-lsp, php-lsp, swift-lsp
```

</details>

## Browser game

A game that runs in the browser (three.js or Phaser).

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **awesome-gamedev-agent-skills** — 79 skills for 12 engines plus a router that loads only the relevant ones.
- **threejs-game-skills** — Nine skills — game director, gameplay systems, graphics, UI, debug/profiling, QA, 3D/image/audio generation.
- **Playwright** — Drives a real browser — navigate, click, fill forms, screenshot, assert.

**Add only if:**

- 2D / pixel art → pixelfx
- Pixel-art objects that must rotate → ply2d (sprite-stacking)
- Procedurally generated worlds or textures → FastNoise Lite
- Starting from a one-line idea → godogen

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
# add its marketplace, then install router + one engine bundle (not the full gamedev bundle)
npx skills add gamedev-skills/awesome-gamedev-agent-skills
npx skills add majidmanzarpour/threejs-game-skills --skill '*' -a claude-code -g -y
/plugin install playwright@claude-plugins-official
# or: claude mcp add playwright npx @playwright/mcp@latest
```

</details>

## Short-form video channel

Reels, Shorts and TikToks from your own footage.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **HyperFrames** — Write HTML, render video — compositions, GSAP animation, captions, voice-over, website-to-video; MP4/MOV/WebM.
- **ffmpeg-skill** — Local FFmpeg editing that checks its own output; templates for TikTok, Reels, Shorts, YouTube, podcast.
- **Ghost Editor** — Raw talking-head take in, captioned vertical reel with B-roll and motion graphics out.

**Add only if:**

- Cutting clips from long videos or podcasts → Claude Shorts
- Voice-over or music → ElevenLabs

**Skip:** MotionClone

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
claude plugin marketplace add heygen-com/hyperframes
# or skills only: npx skills add heygen-com/hyperframes
npx ffmpeg-skill
git clone https://github.com/kurbaitaev/ghost-editor ~/.claude/skills/ghost-editor
```

</details>

## Explainer or launch video

Animated product or explainer videos made from code.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **HyperFrames** — Write HTML, render video — compositions, GSAP animation, captions, voice-over, website-to-video; MP4/MOV/WebM.
- **ElevenLabs** — Text-to-speech, voice design and cloning, music, sound effects, transcription; image and video generation.

**Add only if:**

- The team writes React and prefers it → Remotion
- Generated imagery → fal MCP
- Maths, physics or algorithm topics → Manim skills, Manim Community
- A promo film for a web or desktop product, built on Remotion → video-shotcraft
- The visual style matters more than the engine → Lemo-Opuscar

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
claude plugin marketplace add heygen-com/hyperframes
# or skills only: npx skills add heygen-com/hyperframes
claude mcp add --transport http elevenlabs https://api.elevenlabs.io/v1/mcp
# then /mcp to sign in; companion skills: npx skills add elevenlabs/skills
```

</details>

## Shopify store

A Shopify store, theme or app.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **Shopify AI Toolkit** — Shopify docs and schemas, GraphQL/Liquid/extension code validation, store workflows, migrations.
- **Impeccable** — Builds on Anthropic's frontend-design with 24 commands (shape, critique, audit, polish…) and anti-pattern detection.
- **Marketing (Anthropic)** — Brand-voice review, campaign plans, competitive briefs, content, email sequences, SEO audit; connectors for Ahrefs, Canva, HubSpot, Klaviyo and more.

**Add only if:**

- Choosing products and suppliers first → nexscope ecommerce-skills
- Running paid ads → Windsor.ai
- Payments outside Shopify → Stripe

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
claude plugin install shopify-ai-toolkit@claude-plugins-official
/plugin marketplace add pbakaus/impeccable
/plugin install impeccable@impeccable
/plugin install marketing@knowledge-work-plugins
```

</details>

## Data analysis and reporting

Questions answered from data, delivered as reports or decks.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **data (Anthropic)** — SQL, statistical analysis, dashboards, and validation before sharing.
- **document-skills (docx, pptx, xlsx, pdf)** — Create and edit Word, PowerPoint, Excel and PDF files.

**Add only if:**

- Data lives in Databricks → Databricks
- Diagrams in the report → Diagram Design

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
/plugin marketplace add anthropics/knowledge-work-plugins
/plugin install data@knowledge-work-plugins
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

</details>

## Business automation

Connecting SaaS apps and running recurring jobs.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.

**Add only if:**

- You use Zapier or want the widest app coverage → Zapier MCP
- You self-host n8n → n8n-MCP
- Team tools → Slack, Notion, Linear, Asana, Atlassian

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
```

</details>

## Joining an existing codebase

Understanding and safely changing code you did not write.

**Install:**

- **find-skills** — Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.
- **claude-code-setup** — Scans a repository read-only and recommends hooks, skills, MCP servers and subagents for it.
- **security-guidance** — Checks Claude's diffs for common vulnerability patterns.
- **Language server plugins (11 languages)** — Go-to-definition, references and live type errors for TypeScript, Python, Go, Rust, C/C++, C#, Java, Kotlin, Lua, PHP and Swift.
- **code-review** — Parallel review agents over a change set before commit.
- **Context7** — Injects current, version-specific library documentation so the model stops inventing APIs.

**Add only if:**

- The codebase is large → Graphify, Archify

<details><summary>Copy-paste install commands</summary>

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
/plugin install claude-code-setup@claude-plugins-official
/plugin install security-guidance@claude-plugins-official
/plugin install typescript-lsp@claude-plugins-official
# others: pyright-lsp, gopls-lsp, rust-analyzer-lsp, clangd-lsp, csharp-lsp, jdtls-lsp, kotlin-lsp, lua-lsp, php-lsp, swift-lsp
/plugin install code-review@claude-plugins-official
/plugin install context7@claude-plugins-official
# or: claude mcp add --scope user context7 -- npx -y @upstash/context7-mcp
```

</details>
