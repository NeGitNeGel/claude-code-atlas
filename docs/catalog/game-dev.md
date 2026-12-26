# Game development

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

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
| [Bob (bndrwe)](#bob-bndrwe) | 🟡 situational | cli | low | own folder |
| [Claude Code Game Studios](#claude-code-game-studios) | 🟡 situational | template | high | project files |
| [Co-op Anything](#co-op-anything) | 🟡 situational | collection | medium | own folder |
| [Craft Anything](#craft-anything) | 🟡 situational | app | medium | project files |
| [godogen](#godogen) | 🟡 situational | template | medium | project files |
| [NVIDIA Audio2Face-3D](#nvidia-audio2face-3d) | 🟡 situational | library | low | none |
| [OpenGame (nexu-io)](#opengame-nexu-io) | 🟡 situational | app | medium | own folder |
| [ply2d (sprite-stacking)](#ply2d-sprite-stacking) | 🟡 situational | library | low | project files |
| [rea-games](#rea-games) | 🟡 situational | plugin | low | project files |
| [universal-modder](#universal-modder) | 🟡 situational | plugin | high | project files |
| [Effekseer](#effekseer) | 📦 dependency | app | low | own folder |
| [FastNoise Lite](#fastnoise-lite) | 📦 dependency | library | low | project files |
| [FastNoise2](#fastnoise2) | 📦 dependency | library | low | project files |
| [Godot Engine](#godot-engine) | 📦 dependency | library | low | none |
| [Jolt Physics](#jolt-physics) | 📦 dependency | library | low | project files |
| [Material Maker](#material-maker) | 📦 dependency | app | low | own folder |
| [meshoptimizer](#meshoptimizer) | 📦 dependency | library | low | project files |
| [ozz-animation](#ozz-animation) | 📦 dependency | library | low | project files |
| [Phaser](#phaser) | 📦 dependency | library | low | none |
| [Rapier](#rapier) | 📦 dependency | library | low | none |
| [Recast Navigation](#recast-navigation) | 📦 dependency | library | low | project files |
| [Terrain3D](#terrain3d) | 📦 dependency | library | low | project files |
| [The Forge](#the-forge) | 📦 dependency | library | low | project files |
| [three.js](#threejs) | 📦 dependency | library | low | none |
| [Voxel Tools for Godot](#voxel-tools-for-godot) | 📦 dependency | library | low | project files |
| [Wicked Engine](#wicked-engine) | 📦 dependency | library | low | project files |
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

### Bob (bndrwe)

🟡 situational · cli · community (bndrwe) · ★ 4.3k (2026-12)

Small modelling and rendering program for agents. Builds parts, scenes and animations from short scripts, checks that they are closed solids, and exports GLB, STL, 3MF, STEP and more.

| | |
| --- | --- |
| Use when | Printable parts, simple game models or product renders described in words, without opening Blender. |
| Avoid when | Hand sculpting or work on existing textured or animated models — it imports shapes and plain materials only. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Requires | 64-bit Windows, Linux or macOS, optional: Python 3 for the MCP server and live preview |
| Notes | The Windows and macOS programs are marked experimental; the Linux one is the main build. The installer checks the program against the release's checksums, adds a user-level skill and, on Windows, extends the user PATH. Procedural materials reach other tools as a plain base colour unless its Blender add-on is used. Speed figures are its own benchmarks. New project (December 2026). MIT. |
| Source | <https://github.com/bndrwe/bob> |

```text
# read the installer for your system, then run it: https://github.com/bndrwe/bob#how-to-use-it
# optional: the installer prints the line that adds its MCP server
```

<sub>Evidence: [1](https://github.com/bndrwe/bob) · [2](https://github.com/bndrwe/bob/blob/main/tools/install.ps1) · [3](https://github.com/bndrwe/bob/blob/main/tools/mcp/README.md)</sub>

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

### Co-op Anything

🟡 situational · collection · community (cranebeaker) · ★ 2.4k (2026-12)

Playbook, skills and a small MCP server for adding co-op to a single-player PC game, by reviving an existing mod or building one. Includes sync-test tools and a directory of 230+ co-op mods and gaps.

| | |
| --- | --- |
| Use when | Co-op mods for single-player games you own. |
| Avoid when | Adding multiplayer to your own game — use your engine's networking instead. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Requires | the game installed on every player's PC, Python 3.9+ and PyYAML for the MCP server, often: a reverse-engineering tool such as REA or Ghidra |
| Notes | Its rules tell the agent to ask before installing software or using accounts, to work on a copy of the game, and to leave anti-cheat alone; these are instructions, not a sandbox. It also tells the agent to send what it learned back as a pull request, opened as a draft for you to review. Building from nothing means reverse engineering and can take many agent hours. MIT. |
| Source | <https://github.com/cranebeaker/coop-anything> |

```text
git clone https://github.com/cranebeaker/coop-anything
# open the clone in Claude Code: its project skills and MCP server are offered there
```

<sub>Evidence: [1](https://github.com/cranebeaker/coop-anything) · [2](https://github.com/cranebeaker/coop-anything/blob/main/AGENTS.md) · [3](https://github.com/cranebeaker/coop-anything/blob/main/playbook/mcp.md)</sub>

### Craft Anything

🟡 situational · app · community (ArtCraft (storytold)) · ★ 56.1k (2026-12)

Studies a website, app or game, has Claude Code build a new version of it, then compares the result with the original and refines it. Desktop app, CLI and MCP server.

| | |
| --- | --- |
| Use when | Rebuilding or migrating a website, app or game that you own or have permission to examine. |
| Avoid when | Copying someone else's product — copyright, trademark and licence-terms risk. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | yes |
| Requires | a signed-in Claude Code for building; inspecting needs no AI, optional: Ghidra for deeper study of programs; a fal.ai key for generated pictures and 3D models |
| Notes | Early alpha. Auto mode is on by default, so the builder runs most commands without asking; turn it off in Settings → Safety to be asked. The default clean-room mode works only from what is visible from outside, but it is a rule and not a sandbox; Deep mode reads the original's code. Has 320 tools, offered to an agent in groups; Deep builds load them all. Connecting it to Claude Code adds an MCP server and a skill to the user's configuration. MIT or Apache 2.0. |
| Source | <https://github.com/storytold/craft-anything> |

```text
# app for Windows, macOS or Linux: https://github.com/storytold/craft-anything/releases
# optional, connects it to Claude Code: craft-anything-cli setup
```

<sub>Evidence: [1](https://github.com/storytold/craft-anything) · [2](https://github.com/storytold/craft-anything/blob/main/docs/claude-code.md) · [3](https://github.com/storytold/craft-anything/blob/main/docs/STATUS.md)</sub>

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

### OpenGame (nexu-io)

🟡 situational · app · community (nexu-io) · ★ 7.8k (2026-12)

Local studio and MCP server for making browser games with your agent, with 25 playable templates to remix, headless playtests, trailers and export for web portals and playable ads.

| | |
| --- | --- |
| Use when | Small browser games, portrait mini-games or playable ads that start from a template. |
| Avoid when | Unity, Unreal or Godot projects — it makes HTML5 and three.js games, despite the "Unity & Unreal" tagline. |
| Context cost | medium |
| Writes to | own folder |
| Paid | optional |
| Needs your own machine | yes |
| Requires | Git, Git LFS and Node.js 22.18+, Chrome or Chromium for playtests; FFmpeg for trailers, optional: provider keys or an OpenDesign account for generated media and hosting |
| Notes | Usage reporting is on by default, local builds included; turn it off in the studio's Privacy settings or with DO_NOT_TRACK=1. Chats started in its studio approve the agent's permission requests automatically unless switched to on-request. Its skill can also extract models from installed games; those assets keep their owner's terms. The built-in templates may contain third-party engine files, so do not ship one unchanged. Apache 2.0. |
| Source | <https://github.com/nexu-io/opengame> |

```text
npx skills add https://github.com/nexu-io/opengame/tree/skills --skill opengame
# then run the studio and MCP server from a source checkout: https://github.com/nexu-io/opengame/blob/main/docs/opengame-setup.md
```

<sub>Evidence: [1](https://github.com/nexu-io/opengame) · [2](https://github.com/nexu-io/opengame/blob/main/docs/opengame-setup.md) · [3](https://github.com/nexu-io/opengame/blob/main/tracking/README.md)</sub>

### ply2d (sprite-stacking)

🟡 situational · library · community (Daniel White (danielwh2)) · ★ 3.2k (2026-12)

Rotatable fake-3D pixel art from stacked slices, drawn on a plain 2D canvas. Imports common 3D and voxel files, has adapters for React, Godot, Phaser and Unity, and a skill that builds models from four drawn views.

| | |
| --- | --- |
| Use when | Top-down or 2.5D pixel-art games where vehicles, props or buildings must turn. |
| Avoid when | Perspective cameras, realistic materials, or a page that already loads a 3D engine. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Node.js 20+ for the library and converter, for the skill's four-view slicer: Python 3 with Pillow and NumPy |
| Notes | Formerly the sprite-stacking repository. Young project (created November 2026, version 0.1). No runtime dependencies. MIT. |
| Source | <https://github.com/danielwh2/ply2d> |

```text
npm i ply2d
# the skill: npx skills add danielwh2/ply2d
```

<sub>Evidence: [1](https://github.com/danielwh2/ply2d)</sub>

### rea-games

🟡 situational · plugin · community (erkamyaman) · ★ 949 (2026-12)

Records how a game behaves, writes a behaviour spec, rebuilds it in another engine (web, Godot, Bevy, Unity) and compares the two frame by frame.

| | |
| --- | --- |
| Use when | Porting a small game that you own, or whose licence allows it, to another engine with proof that the rules match. |
| Avoid when | Network games, or games whose clock and random numbers cannot be controlled. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Node.js 22+, Playwright with Chromium for browser games, for engine ports: Godot 4.4, Rust or the .NET 11 SDK |
| Notes | Matches behaviour, not looks; the rebuild needs its own art, sound and name. The ten bundled examples are small open-source browser games; only some have Godot or Bevy ports, and Unity is shown for 2048 alone. No hooks. MIT. |
| Source | <https://github.com/erkamyaman/rea-games> |

```text
/plugin marketplace add erkamyaman/rea-games
/plugin install rea-games@rea-games
```

<sub>Evidence: [1](https://github.com/erkamyaman/rea-games) · [2](https://github.com/erkamyaman/rea-games/blob/main/docs/STATUS.md)</sub>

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

### Effekseer

📦 dependency · app · community (Effekseer Project) · ★ 2.9k (2026-12)

Particle effect editor with runtimes that play the effects inside your game engine or application.

| | |
| --- | --- |
| Use when | A game that needs hand-designed effects such as fire, magic or explosions. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Notes | Effects are authored in the editor; the game needs the matching runtime or engine plug-in. MIT. |
| Source | <https://github.com/effekseer/Effekseer> |

<sub>Evidence: [1](https://github.com/effekseer/Effekseer)</sub>

### FastNoise Lite

📦 dependency · library · community (Auburn) · ★ 3.7k (2026-12)

Small noise generation library for terrain, caves and textures in 16 languages, including JavaScript, C#, C++, Rust, Go, GLSL and HLSL.

| | |
| --- | --- |
| Use when | Procedural worlds or textures outside C++, or in C++ when a single header is enough. |
| Avoid when | Godot 4, which already has this noise built in, or C++ worlds so large that noise speed is the bottleneck — use FastNoise2. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | fastnoise2 |
| Notes | 2D and 3D noise only. In the author's own C++ benchmark FastNoise2 is roughly 4 to 8 times faster. A web preview lets you tune the values before coding. MIT. |
| Source | <https://github.com/Auburn/FastNoiseLite> |

```text
npm install fastnoise-lite  # JavaScript / TypeScript
# other languages: copy the file for your language from the repository
```

<sub>Evidence: [1](https://github.com/Auburn/FastNoiseLite) · [2](https://docs.godotengine.org/en/stable/classes/class_fastnoiselite.html)</sub>

### FastNoise2

📦 dependency · library · community (Auburn) · ★ 1.7k (2026-12)

Node-based noise generation library in C++ for terrain and textures, using the processor vector instructions.

| | |
| --- | --- |
| Use when | A C++ project that generates large worlds procedurally and needs speed. |
| Avoid when | Small maps, where the engine's built-in noise is enough. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | A C++17 toolchain |
| Conflicts with | fastnoise-lite |
| Notes | Includes a visual node editor. MIT. |
| Source | <https://github.com/Auburn/FastNoise2> |

<sub>Evidence: [1](https://github.com/Auburn/FastNoise2)</sub>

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

### Jolt Physics

📦 dependency · library · community (Jorrit Rouwe) · ★ 13.6k (2026-12)

Rigid body physics and collision detection library in C++, built to use many cores.

| | |
| --- | --- |
| Use when | A C++ game or engine that needs 3D physics. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | A C++ toolchain |
| Notes | Godot 4.4 and later include Jolt as a built-in physics engine, so nothing extra is needed there; the separate godot-jolt extension is in maintenance mode. MIT. |
| Source | <https://github.com/jrouwe/JoltPhysics> |

<sub>Evidence: [1](https://github.com/jrouwe/JoltPhysics)</sub>

### Material Maker

📦 dependency · app · community (RodZill4) · ★ 6.7k (2026-12)

Node-based app that makes procedural textures and paints 3D models.

| | |
| --- | --- |
| Use when | A 3D game that needs its own materials without paid software. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Notes | A separate desktop application built on Godot; this entry does not connect it to Claude. MIT. |
| Source | <https://github.com/RodZill4/material-maker> |

<sub>Evidence: [1](https://github.com/RodZill4/material-maker)</sub>

### meshoptimizer

📦 dependency · library · community (Arseny Kapoulkine) · ★ 9.7k (2026-12)

Library that shrinks and reorders 3D meshes so they load and render faster; includes the gltfpack tool for glTF files.

| | |
| --- | --- |
| Use when | 3D models are too heavy for the web or a phone. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Notes | gltfpack is also published as a prebuilt download and an npm package. Keep the original models, since simplification loses detail. MIT. |
| Source | <https://github.com/zeux/meshoptimizer> |

<sub>Evidence: [1](https://github.com/zeux/meshoptimizer)</sub>

### ozz-animation

📦 dependency · library · community (Guillaume Blanc) · ★ 3.5k (2026-12)

C++ library and converter tools for playing and blending 3D skeletal animation.

| | |
| --- | --- |
| Use when | A custom C++ engine that needs character animation. |
| Avoid when | The engine already animates skeletons, as Unity, Unreal and Godot do. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | A C++17 toolchain |
| Notes | MIT. |
| Source | <https://github.com/guillaumeblanc/ozz-animation> |

<sub>Evidence: [1](https://github.com/guillaumeblanc/ozz-animation)</sub>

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

### Recast Navigation

📦 dependency · library · community (Recast Navigation) · ★ 8.9k (2026-12)

Navigation mesh generation, pathfinding and crowd movement for games, in C++.

| | |
| --- | --- |
| Use when | Characters in a custom engine that must find their way around 3D levels. |
| Avoid when | The engine already offers navigation — Unity, Unreal and Godot build on Recast. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | A C++ toolchain |
| Notes | Zlib licence. |
| Source | <https://github.com/recastnavigation/recastnavigation> |

<sub>Evidence: [1](https://github.com/recastnavigation/recastnavigation)</sub>

### Terrain3D

📦 dependency · library · community (Tokisan Games) · ★ 5.6k (2026-12)

Editable terrain system for Godot 4: sculpting, texture painting, foliage and levels of detail.

| | |
| --- | --- |
| Use when | A Godot 3D game with large outdoor ground. |
| Avoid when | 2D games, or terrain that needs caves and overhangs — use a voxel tool. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | Godot 4 |
| Notes | Added to a Godot project as an add-on; sculpting is done by hand in the editor. MIT. |
| Source | <https://github.com/TokisanGames/Terrain3D> |

<sub>Evidence: [1](https://github.com/TokisanGames/Terrain3D)</sub>

### The Forge

📦 dependency · library · community (Confetti) · ★ 5.9k (2026-12)

Cross-platform C++ rendering framework for DirectX 12, Vulkan and Metal.

| | |
| --- | --- |
| Use when | Building your own renderer or engine for several platforms. |
| Avoid when | Making a game rather than a renderer — use a game engine. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | A C++ toolchain, Deep graphics programming experience |
| Notes | Apache 2.0; console support needs a separate licence from the authors. |
| Source | <https://github.com/ConfettiFX/The-Forge> |

<sub>Evidence: [1](https://github.com/ConfettiFX/The-Forge)</sub>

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

### Voxel Tools for Godot

📦 dependency · library · community (Zylann) · ★ 4.5k (2026-12)

Voxel terrain for Godot 4, blocky or smooth, that can be edited while the game runs.

| | |
| --- | --- |
| Use when | A Godot game with diggable, destructible or endless terrain. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | Godot 4 |
| Notes | Ships as an engine module or an extension; check which build matches your Godot version before starting. MIT. |
| Source | <https://github.com/Zylann/godot_voxel> |

<sub>Evidence: [1](https://github.com/Zylann/godot_voxel)</sub>

### Wicked Engine

📦 dependency · library · community (Turánszki János) · ★ 7.5k (2026-12)

Open-source 3D engine in C++ with its own editor, Lua scripting, real-time ray tracing, physics, terrain and pathfinding.

| | |
| --- | --- |
| Use when | A 3D game or graphics project in C++ or Lua where high-end lighting matters and you accept building the engine from source. |
| Avoid when | A first game, a browser or Android game, or when you want a large community and ready-made assets — use Godot or Unreal. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Visual Studio on Windows, Xcode on macOS, or CMake with a C++17 compiler and SDL2 on Linux, A modern graphics card; ray tracing needs one that supports it |
| Notes | Has no Claude skill or MCP server of its own; Claude works through its C++ and Lua documentation. Jolt Physics is already inside, so do not add it separately. Console builds need extension files that are not public. MIT. |
| Source | <https://github.com/turanszkij/WickedEngine> |

<sub>Evidence: [1](https://github.com/turanszkij/WickedEngine) · [2](https://github.com/turanszkij/WickedEngine/blob/master/features.txt)</sub>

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
