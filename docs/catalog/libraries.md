# Libraries and engines (project dependencies)

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-24 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Godot Engine](#godot-engine) | 📦 dependency | library | low | none |
| [librosa](#librosa) | 📦 dependency | library | low | project files |
| [Manim Community](#manim-community) | 📦 dependency | library | low | project files |
| [Phaser](#phaser) | 📦 dependency | library | low | none |
| [Rapier](#rapier) | 📦 dependency | library | low | none |
| [three.js](#threejs) | 📦 dependency | library | low | none |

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
