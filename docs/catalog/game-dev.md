# Game development

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-23 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [awesome-gamedev-agent-skills](#awesome-gamedev-agent-skills) | 🟢 core | plugin | low | none |
| [Godot AI](#godot-ai) | 🟢 core | mcp | medium | own folder |
| [MCP for Unity (CoplayDev)](#mcp-for-unity-coplaydev) | 🟢 core | mcp | medium | own folder |
| [Unreal Engine skills (Epic, official)](#unreal-engine-skills-epic-official) | 🟢 core | plugin | low | none |
| [Blender MCP](#blender-mcp) | 🔵 recommended | mcp | medium | none |
| [pixelfx](#pixelfx) | 🔵 recommended | plugin | low | none |
| [threejs-game-skills](#threejs-game-skills) | 🔵 recommended | skill | low | none |
| [AI Game Developer (ivanmurzak/unity-mcp)](#ai-game-developer-ivanmurzakunity-mcp) | 🟡 situational | mcp | medium | own folder |
| [blender-skills](#blender-skills) | 🟡 situational | skill | low | own folder |
| [Claude Code Game Studios](#claude-code-game-studios) | 🟡 situational | template | high | project files |
| [godogen](#godogen) | 🟡 situational | template | medium | project files |
| [NVIDIA Audio2Face-3D](#nvidia-audio2face-3d) | 🟡 situational | library | low | none |
| [universal-modder](#universal-modder) | 🟡 situational | plugin | high | project files |
| [Godot Engine](#godot-engine) | 📦 dependency | library | low | none |
| [Phaser](#phaser) | 📦 dependency | library | low | none |
| [Rapier](#rapier) | 📦 dependency | library | low | none |
| [three.js](#threejs) | 📦 dependency | library | low | none |
| [better-godot-mcp](#better-godot-mcp) | 🔴 avoid | mcp | medium | none |
| [dsh-game-studio](#dsh-game-studio) | 🔴 avoid | plugin | low | none |
| [OhMyGame](#ohmygame) | 🔴 avoid | app | low | none |

### awesome-gamedev-agent-skills

🟢 core · plugin · community (gamedev-skills) · ★ 8.6k (2026-12)

79 skills for 12 engines plus a router that loads only the relevant ones.

| | |
| --- | --- |
| Use when | Every game project — install the router and your engine only. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/gamedev-skills/awesome-gamedev-agent-skills> |

```text
# add its marketplace, then install router + one engine bundle (not the full gamedev bundle)
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

<sub>Evidence: [1](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)</sub>

### Godot AI

🟢 core · mcp · community (hi-godot) · ★ 3.1k (2026-12)

MCP server and editor plugin for a live Godot editor — 46 tools for scenes, nodes, scripts, signals, UI, animation.

| | |
| --- | --- |
| Use when | Every Godot project. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Requires | Godot 4.7+, uv |
| Conflicts with | better-godot-mcp |
| Notes | GDScript is fully supported; C# is text-only (no build or compiler errors). |
| Source | <https://github.com/hi-godot/godot-ai> |

```text
# put a release in addons/godot_ai/, enable it in Project Settings → Plugins, press Configure next to Claude Code
```

<sub>Evidence: [1](https://github.com/hi-godot/godot-ai)</sub>

### MCP for Unity (CoplayDev)

🟢 core · mcp · community (CoplayDev)

Assets, scenes, scripts and editor automation in Unity.

| | |
| --- | --- |
| Use when | Unity projects. Unity's own MCP (inside the Unity AI Assistant package) is the official alternative. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Requires | Unity 2021.3 LTS+, Python 3.10+, uv |
| Conflicts with | ai-game-developer |
| Source | <https://github.com/CoplayDev/unity-mcp> |

```text
# install the Unity package, then configure Claude Code from its window
```

<sub>Evidence: [1](https://mcpservers.org/en/servers/github-com-coplaydev-unity-mcp) · [2](https://unity.com/blog/mcp-servers-game-development)</sub>

### Unreal Engine skills (Epic, official)

🟢 core · plugin · official vendor (Epic Games)

Workflows for driving the Unreal Editor over MCP, plus a SessionStart hook that detects Unreal projects.

| | |
| --- | --- |
| Use when | Every Unreal project. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Requires | Unreal Editor running with ModelContextProtocol and AllToolsets plugins, bash on PATH |
| Source | <https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin> |

```text
/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin)</sub>

### Blender MCP

🔵 recommended · mcp · community (Siddharth Ahuja)

Drives a live Blender — modelling, materials, scene inspection, viewport screenshots, Poly Haven and Sketchfab assets, Python.

| | |
| --- | --- |
| Use when | Any 3D asset work. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Requires | Blender, uv |
| Notes | Can execute arbitrary Python inside Blender. New installs use the package name mcp-for-blender. |
| Source | <https://github.com/ahujasid/mcp-for-blender> |

```text
claude mcp add blender uvx mcp-for-blender
# plus the Blender add-on, then Connect to Claude in Blender's sidebar
```

<sub>Evidence: [1](https://raw.githubusercontent.com/ahujasid/blender-mcp/HEAD/README.md)</sub>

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

### threejs-game-skills

🔵 recommended · skill · community (majidmanzarpour) · ★ 2.6k (2026-12)

Nine skills — game director, gameplay systems, graphics, UI, debug/profiling, QA, 3D/image/audio generation.

| | |
| --- | --- |
| Use when | Browser games in three.js. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/majidmanzarpour/threejs-game-skills> |

```text
npx skills add majidmanzarpour/threejs-game-skills --skill '*' -a claude-code -g -y
```

<sub>Evidence: [1](https://github.com/majidmanzarpour/threejs-game-skills)</sub>

### AI Game Developer (ivanmurzak/unity-mcp)

🟡 situational · mcp · community (Ivan Murzak)

One MCP server for Unity, Unreal and Godot editors; generates skills from the editor.

| | |
| --- | --- |
| Use when | You work across several engines and want one server. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Conflicts with | unity-mcp |
| Source | <https://github.com/IvanMurzak/Unity-MCP> |

```text
# install the Unity package, Window → AI Game Developer → Auto-generate skills
```

<sub>Evidence: [1](https://claudemarketplaces.com/mcp/category/game-dev)</sub>

### blender-skills

🟡 situational · skill · community (arjun988) · ★ 4.9k (2026-12)

94 Blender skills — modelling, UV, texturing, rigging, animation, export to Unity/Unreal/Godot.

| | |
| --- | --- |
| Use when | Serious asset production on top of Blender MCP. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Requires | Blender MCP |
| Source | <https://github.com/arjun988/blender-skills> |

```text
# copy the repo's .claude/skills into your project
```

<sub>Evidence: [1](https://github.com/arjun988/blender-skills)</sub>

### Claude Code Game Studios

🟡 situational · template · community (Donchitos) · ★ 42k (2026-12)

A game-studio project template — 49 agents, 75 skills, 15 hooks, 62 document templates; Web, Godot, Unity, Unreal.

| | |
| --- | --- |
| Use when | Starting a large game from zero and you want a full studio process. |
| Avoid when | Adding to an existing project — it is a template, not an add-on. |
| Context cost | **high** |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | Git, Python 3 |
| Notes | Hooks can block commits; its settings also deny force-pushes, recursive deletes and reading secret files. |
| Source | <https://github.com/Donchitos/Claude-Code-Game-Studios> |

```text
git clone https://github.com/Donchitos/Claude-Code-Game-Studios.git my-game
```

<sub>Evidence: [1](https://github.com/Donchitos/Claude-Code-Game-Studios)</sub>

### godogen

🟡 situational · template · community (htdt) · ★ 7.2k (2026-12)

Describe a game; it publishes a fresh repo (Godot, Bevy, Babylon.js or three.js) where the agent builds, generates assets and checks the result.

| | |
| --- | --- |
| Use when | Fast prototypes from a one-line idea. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | no |
| Requires | Engine toolchain, Python 3, Blender recommended, NVIDIA GPU or paid APIs for assets |
| Source | <https://github.com/htdt/godogen> |

```text
./publish.sh --engine godot --agent claude --out ~/my-game
```

<sub>Evidence: [1](https://github.com/htdt/godogen)</sub>

### NVIDIA Audio2Face-3D

🟡 situational · library · official vendor (NVIDIA)

Facial animation and lip-sync from audio; Unreal Engine 5 and Maya plugins.

| | |
| --- | --- |
| Use when | Speaking 3D characters. No Claude MCP or skill exists; it is set up on the engine side. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Requires | NVIDIA GPU, Unreal Engine 5 or Maya |
| Source | <https://github.com/NVIDIA/Audio2Face-3D> |

<sub>Evidence: [1](https://raw.githubusercontent.com/NVIDIA/Audio2Face-3D/release/README.md)</sub>

### universal-modder

🟡 situational · plugin · community (rehan-remade) · ★ 8.9k (2026-12)

Mods PC games you own — finds the engine, reads code, builds the mod, generates assets with fal, tests in the running game.

| | |
| --- | --- |
| Use when | Single-player mods for games you own. |
| Context cost | **high** |
| Writes to | **project files** |
| Paid | yes |
| Needs your own machine | yes |
| Requires | Git, Python 3.10+, FFmpeg, fal key or local ComfyUI |
| Notes | Can take over mouse and keyboard and install loaders (asks first); refuses anti-cheat and DRM work; multi-agent runs multiply token use. |
| Source | <https://github.com/rehan-remade/universal-modder> |

```text
/plugin marketplace add rehan-remade/universal-modder
/plugin install universal-modder@universal-modder
```

<sub>Evidence: [1](https://github.com/rehan-remade/universal-modder)</sub>

### Godot Engine

📦 dependency · library · official vendor (Godot Foundation)

Open-source 2D/3D engine; lean for 2D and pixel-art games.

| | |
| --- | --- |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Source | <https://github.com/godotengine/godot> |

<sub>Evidence: [1](https://mcp.directory/blog/godot-vs-unity-vs-blender-mcp-skills-2026)</sub>

### Phaser

📦 dependency · library · official vendor (Phaser Studio)

HTML5 2D game framework.

| | |
| --- | --- |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/phaserjs/phaser> |

```text
npm install phaser
```

<sub>Evidence: [1](https://github.com/phaserjs/phaser)</sub>

### Rapier

📦 dependency · library · official vendor (Dimforge)

2D/3D physics in Rust with JavaScript/TypeScript packages.

| | |
| --- | --- |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/dimforge/rapier> |

<sub>Evidence: [1](https://github.com/dimforge/rapier)</sub>

### three.js

📦 dependency · library · official vendor (mrdoob)

WebGL/WebGPU 3D library for the browser.

| | |
| --- | --- |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/mrdoob/three.js> |

```text
npm install three
```

<sub>Evidence: [1](https://github.com/mrdoob/three.js)</sub>

### better-godot-mcp

🔴 avoid · mcp · community (n24q02m)

Composite Godot MCP server.

| | |
| --- | --- |
| Avoid when | Godot AI is available — larger, more complete, actively released. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Conflicts with | godot-ai |
| Source | <https://github.com/n24q02m/better-godot-mcp> |

<sub>Evidence: [1](https://claudemarketplaces.com/mcp/category/game-dev)</sub>

### dsh-game-studio

🔴 avoid · plugin · community (ZSeven-W)

Game builder plugin for DeepSeek Harness.

| | |
| --- | --- |
| Avoid when | Built for DeepSeek Harness; it does not run in Claude Code. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/ZSeven-W/dsh-game-studio> |

<sub>Evidence: [1](https://github.com/ZSeven-W/dsh-game-studio)</sub>

### OhMyGame

🔴 avoid · app · community (WhiteTowerAI)

A separate desktop app for making games with AI.

| | |
| --- | --- |
| Avoid when | A separate desktop app, not a Claude Code add-on. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | yes |
| Source | <https://github.com/WhiteTowerAI/ohmygame> |

<sub>Evidence: [1](https://github.com/WhiteTowerAI/ohmygame)</sub>
