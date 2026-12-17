# Web animation and motion

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-17 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [GSAP skills (official)](#gsap-skills-official) | 🔵 recommended | plugin | low | none |
| [HyperFrames](#hyperframes) | 🔵 recommended | plugin | low | project files |
| [pixelfx](#pixelfx) | 🔵 recommended | plugin | low | none |
| [Emil Kowalski skills](#emil-kowalski-skills) | 🟡 situational | skill | low | none |
| [Magic UI MCP](#magic-ui-mcp) | 🟡 situational | mcp | medium | project files |
| [React Bits MCP](#react-bits-mcp) | 🟡 situational | mcp | medium | project files |
| [Scrolltide AI Studio](#scrolltide-ai-studio) | 🟡 situational | plugin | low | project files |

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
