# Libraries and engines (project dependencies)

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [flare-redact](#flare-redact) | 🟡 situational | library | low | project files |
| [ply2d (sprite-stacking)](#ply2d-sprite-stacking) | 🟡 situational | library | low | project files |
| [FastNoise Lite](#fastnoise-lite) | 📦 dependency | library | low | project files |
| [FastNoise2](#fastnoise2) | 📦 dependency | library | low | project files |
| [Godot Engine](#godot-engine) | 📦 dependency | library | low | none |
| [Jolt Physics](#jolt-physics) | 📦 dependency | library | low | project files |
| [librosa](#librosa) | 📦 dependency | library | low | project files |
| [Manim Community](#manim-community) | 📦 dependency | library | low | project files |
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

### flare-redact

🟡 situational · library · community (Umud Hasanli (flare-collection)) · ★ 57 (2026-12)

Masks API keys and personal data in logs, error reports, LLM prompts and commits by reading the values. Also runs as a local gateway that masks what Claude Code sends to the model.

| | |
| --- | --- |
| Use when | Apps that log or send customer data to an AI provider, or repositories where keys could be committed. |
| Avoid when | You need guaranteed anonymisation or legal compliance from the tool alone. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Node.js 20+; Python, Go, Rust, Java and .NET versions exist |
| Notes | Detection is best effort. National IDs, and names in free text, are only caught when those groups are switched on. With the gateway, all model traffic including your login passes through a local process; it listens only on your own machine by default and its code is written not to log request contents. New project with few stars. No runtime dependencies or install scripts. MIT. |
| Source | <https://github.com/flare-collection/flare-redact> |

```text
npm install flare-redact
# optional pre-commit check: npx flare-redact init --hook
# optional gateway for Claude Code: npx flare-redact gateway --upstream https://api.anthropic.com, then follow the README's coding-agents section
```

<sub>Evidence: [1](https://github.com/flare-collection/flare-redact) · [2](https://github.com/flare-collection/flare-redact/blob/main/docs/guide.md) · [3](https://github.com/flare-collection/flare-redact/blob/main/docker/README.md)</sub>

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

### librosa

📦 dependency · library · community (librosa team) · ★ 10.4k (2026-12)

Python library for audio and music analysis: tempo and beat tracking, onsets, spectrograms and pitch features.

| | |
| --- | --- |
| Use when | Code has to analyse sound, for example cutting a video to the beat. |
| Avoid when | You need to generate music or speech — it only analyses and processes audio. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | Python |
| Notes | ISC licence. |
| Source | <https://github.com/librosa/librosa> |

```text
pip install librosa
```

<sub>Evidence: [1](https://github.com/librosa/librosa)</sub>

### Manim Community

📦 dependency · library · community (Manim Community) · ★ 44.7k (2026-12)

Python engine for precise mathematical animation: equations, graphs and geometry rendered to video.

| | |
| --- | --- |
| Use when | The video explains maths, physics or algorithms. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | Python 3.11+, FFmpeg |
| Notes | Formulas also need a LaTeX distribution. 3Blue1Brown's own version is a separate, incompatible project (3b1b/manim). MIT. |
| Source | <https://github.com/ManimCommunity/manim> |

```text
pip install manim
```

<sub>Evidence: [1](https://github.com/ManimCommunity/manim)</sub>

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
