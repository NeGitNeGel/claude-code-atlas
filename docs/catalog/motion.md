# Web animation and motion

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [GSAP skills (official)](#gsap-skills-official) | 🔵 recommended | plugin | low | none |
| [HyperFrames](#hyperframes) | 🔵 recommended | plugin | low | project files |
| [pixelfx](#pixelfx) | 🔵 recommended | plugin | low | none |
| [C++ 3D Styles](#c-3d-styles) | 🟡 situational | skill | low | project files |
| [Emil Kowalski skills](#emil-kowalski-skills) | 🟡 situational | skill | low | none |
| [Interfaces (Jakub Krehel)](#interfaces-jakub-krehel) | 🟡 situational | skill | low | none |
| [Lemo-Opuscar](#lemo-opuscar) | 🟡 situational | plugin | low | project files |
| [Magic UI MCP](#magic-ui-mcp) | 🟡 situational | mcp | medium | project files |
| [Motion Design skill (LottieFiles)](#motion-design-skill-lottiefiles) | 🟡 situational | skill | low | none |
| [React Bits MCP](#react-bits-mcp) | 🟡 situational | mcp | medium | project files |
| [Scrolltide AI Studio](#scrolltide-ai-studio) | 🟡 situational | plugin | low | project files |
| [UI Craft](#ui-craft) | 🟡 situational | plugin | medium | own folder |
| [video-shotcraft](#video-shotcraft) | 🟡 situational | skill | medium | project files |

### GSAP skills (official)

🔵 recommended · plugin · official vendor (GreenSock)

Eight skills — core API, timelines, ScrollTrigger, plugins, React/Vue/Svelte, performance.

| | |
| --- | --- |
| Use when | Any project that animates with GSAP (GSAP is free, including plugins). |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/greensock/gsap-skills> |

```text
/plugin marketplace add greensock/gsap-skills
```

<sub>Evidence: [1](https://cdn.jsdelivr.net/gh/greensock/gsap-skills@main/README.md)</sub>

### HyperFrames

🔵 recommended · plugin · official vendor (HeyGen)

Write HTML, render video — compositions, GSAP animation, captions, voice-over, website-to-video; MP4/MOV/WebM.

| | |
| --- | --- |
| Use when | New video projects — the default engine. One entry skill routes to the right workflow. |
| Avoid when | A project already built on Remotion — stay on one engine. |
| Context cost | low |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | no |
| Conflicts with | remotion |
| Notes | `--all` installs every workflow; do not use it unless you need them. |
| Source | <https://github.com/heygen-com/hyperframes> |

```text
claude plugin marketplace add heygen-com/hyperframes
# or skills only: npx skills add heygen-com/hyperframes
```

<sub>Evidence: [1](https://github.com/heygen-com/hyperframes) · [2](https://claude.com/plugins/hyperframes)</sub>

### pixelfx

🔵 recommended · plugin · community (patch-gg) · ★ 4.2k (2026-12)

244 code-based pixel-art effects with sprite-sheet export for Godot, Unity and Phaser, plus a skill that makes new ones.

| | |
| --- | --- |
| Use when | 2D or pixel-art games. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/patch-gg/pixelfx> |

```text
/plugin marketplace add patch-gg/pixelfx
/plugin install pixelfx@pixelfx
```

<sub>Evidence: [1](https://github.com/patch-gg/pixelfx)</sub>

### C++ 3D Styles

🟡 situational · skill · community (petergpt (Peter Gostev)) · ★ 3.0k (2026-12)

Library of 630 animation looks, each with a short clip, a recipe and its C++ code, plus a skill that adapts one to your story and renders the film frame by frame.

| | |
| --- | --- |
| Use when | Short stylised 3D films made entirely from code, or finding a look to adapt. |
| Avoid when | Editing real footage, or quick explainer videos — HyperFrames or Remotion fit better. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Python 3.9+, for rendering: Bash, a C++20 compiler and FFmpeg |
| Notes | Written with OpenAI's tools in mind. Its workflow asks for a final review by a GPT model with a video plugin; in Claude Code that step is not available as written, so check picture and sound yourself. The render scripts expect Bash, so Windows needs WSL or Git Bash. The skill folder is about 50 MB. MIT; third-party footage it refers to is excluded. |
| Source | <https://github.com/petergpt/cpp-3d-styles> |

```text
git clone https://github.com/petergpt/cpp-3d-styles
# open the clone in Claude Code and ask it to read AGENTS.md
```

<sub>Evidence: [1](https://github.com/petergpt/cpp-3d-styles) · [2](https://github.com/petergpt/cpp-3d-styles/blob/main/skills/code-to-video-cpp/SKILL.md)</sub>

### Emil Kowalski skills

🟡 situational · skill · community (Emil Kowalski)

Design-engineering and animation craft — curves, durations, reviews of motion code, Apple design principles.

| | |
| --- | --- |
| Use when | Polishing micro-interactions; works alongside Impeccable. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/emilkowalski/skills> |

```text
npx skills@latest add emilkowalski/skills
```

<sub>Evidence: [1](https://github.com/emilkowalski/skills) · [2](https://claudeskills.info/skills/emilkowalski/skills/)</sub>

### Interfaces (Jakub Krehel)

🟡 situational · skill · community (Jakub Krehel) · ★ 14.4k (2026-12)

17 focused interface skills: typography, colour, layout, motion, accessibility, writing and review.

| | |
| --- | --- |
| Use when | You want to improve one aspect of an interface instead of adopting a whole rule set. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | impeccable |
| Notes | MIT. |
| Source | <https://github.com/jakubkrehel/skills> |

```text
npx skills add jakubkrehel/skills --skill better-typography interface-review -a claude-code
```

<sub>Evidence: [1](https://github.com/jakubkrehel/skills)</sub>

### Lemo-Opuscar

🟡 situational · plugin · community (Lemomo) · ★ 32.1k (2026-12)

Short films made entirely in code in one of about a hundred ready visual styles, or a style of your own.

| | |
| --- | --- |
| Use when | A short film or explainer where the visual style matters most. |
| Avoid when | Editing footage you already have. |
| Context cost | low |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | no |
| Requires | Node.js 20+, FFmpeg 7+, Python 3.11+ |
| Notes | On first use it downloads its library into your home folder, updates it on later runs and installs packages and a headless browser. Code is MIT; the guides and style prompts are CC BY-NC 4.0, so selling them or building them into a commercial product needs a separate licence. Films you make are yours. |
| Source | <https://github.com/lemomo-ai/lemo-opuscar> |

```text
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```

<sub>Evidence: [1](https://github.com/lemomo-ai/lemo-opuscar)</sub>

### Magic UI MCP

🟡 situational · mcp · official vendor (Magic UI)

Catalogue of animated Magic UI components.

| | |
| --- | --- |
| Use when | React project using Magic UI. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | twentyfirst-mcp |
| Source | <https://www.npmjs.com/package/@magicuidesign/mcp> |

```text
npx @magicuidesign/cli@latest install claude
```

<sub>Evidence: [1](https://npmjs.com/package/@magicuidesign/mcp)</sub>

### Motion Design skill (LottieFiles)

🟡 situational · skill · official vendor (LottieFiles) · ★ 4.9k (2026-12)

Timing, easing, choreography and accessibility principles for interface animation, independent of any library.

| | |
| --- | --- |
| Use when | Planning motion before choosing GSAP, CSS or Lottie. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | MIT. |
| Source | <https://github.com/LottieFiles/motion-design-skill> |

```text
npx skills add LottieFiles/motion-design-skill -a claude-code
```

<sub>Evidence: [1](https://github.com/LottieFiles/motion-design-skill)</sub>

### React Bits MCP

🟡 situational · mcp · community (community)

Animations, backgrounds and text effects from React Bits.

| | |
| --- | --- |
| Use when | React project that wants React Bits effects. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Notes | Community-maintained, not by React Bits. |
| Source | <https://www.npmjs.com/package/reactbits-mcp-server> |

```text
# add the reactbits-mcp-server npm package as an MCP server
```

<sub>Evidence: [1](https://www.npmjs.com/package/reactbits-mcp-server)</sub>

### Scrolltide AI Studio

🟡 situational · plugin · community (scrolltide)

Nine scroll-driven site templates (scroll films, parallax, WebGL gradients, self-drawing SVG) checked at scroll checkpoints.

| | |
| --- | --- |
| Use when | A scroll-driven landing or product page. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/scrolltide/ai-studio-skill> |

```text
/plugin marketplace add scrolltide/ai-studio-skill
/plugin install ai-studio@scrolltide
```

<sub>Evidence: [1](https://alphasignal.ai/repo/scrolltide-gives-claude-a-tested-path-to-cinematic-scroll-sites) · [2](https://skillsllm.com/skill/ai-studio-skill)</sub>

### UI Craft

🟡 situational · plugin · community (educlopez) · ★ 650 (2026-12)

Design-engineering skill with anti-slop rules, a craft checklist, 25 slash commands (build, animate, review, polish, audit), two review agents and an MCP quality-gate server.

| | |
| --- | --- |
| Use when | You want an approval bar and review agents for UI work, not just generation rules. |
| Avoid when | Another anti-slop design skill is already installed — the rule sets overlap. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | impeccable, frontend-design, hallmark, taste-skill, unslop-anything, unslop |
| Notes | The plugin also registers an MCP server (check_anti_slop, tokens_lint, acceptance_bar, score_ui) and can keep design memory in a `.ui-craft/` folder. Much smaller user base than Impeccable. |
| Source | <https://github.com/educlopez/ui-craft> |

```text
/plugin marketplace add educlopez/ui-craft
/plugin install ui-craft
```

<sub>Evidence: [1](https://github.com/educlopez/ui-craft) · [2](https://claudepluginhub.com/plugins/educlopez-ui-craft)</sub>

### video-shotcraft

🟡 situational · skill · community (Vincentwei1021) · ★ 28.5k (2026-12)

Product promo videos from your own app or web page with Remotion: real page captures, a library of shot recipes, beat sync and sound design.

| | |
| --- | --- |
| Use when | A polished promo or launch film for a web or desktop product. |
| Avoid when | Projects committed to HyperFrames — it builds on Remotion. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | no |
| Requires | Node.js |
| Notes | The main skill file is long and written in Chinese; the README is also in English and Turkish. Can publish finished videos to social platforms through Upload-Post, which needs its own API key; leave that unset unless you want it. Remotion has its own licence terms for companies. Apache 2.0. |
| Source | <https://github.com/Vincentwei1021/video-shotcraft> |

```text
npx skills add Vincentwei1021/video-shotcraft
```

<sub>Evidence: [1](https://github.com/Vincentwei1021/video-shotcraft)</sub>
