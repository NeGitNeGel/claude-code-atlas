# Video production and editing

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [ElevenLabs](#elevenlabs) | 🔵 recommended | mcp | medium | none |
| [ffmpeg-skill](#ffmpeg-skill) | 🔵 recommended | skill | low | own folder |
| [HyperFrames](#hyperframes) | 🔵 recommended | plugin | low | project files |
| [Manim skills](#manim-skills) | 🔵 recommended | skill | low | none |
| [Remotion](#remotion) | 🔵 recommended | plugin | low | project files |
| [C++ 3D Styles](#c-3d-styles) | 🟡 situational | skill | low | project files |
| [Claude Shorts](#claude-shorts) | 🟡 situational | skill | low | own folder |
| [claude-code-video-toolkit](#claude-code-video-toolkit) | 🟡 situational | template | medium | project files |
| [CoDesign (IMG.LY)](#codesign-imgly) | 🟡 situational | plugin | medium | own folder |
| [fal MCP](#fal-mcp) | 🟡 situational | mcp | medium | none |
| [Ghost Editor](#ghost-editor) | 🟡 situational | skill | low | own folder |
| [Lemo-Opuscar](#lemo-opuscar) | 🟡 situational | plugin | low | project files |
| [video-shotcraft](#video-shotcraft) | 🟡 situational | skill | medium | project files |
| [Whisper](#whisper) | 🟡 situational | cli | low | none |
| [yt-dlp](#yt-dlp) | 🟡 situational | cli | low | none |
| [Manim Community](#manim-community) | 📦 dependency | library | low | project files |
| [MotionClone](#motionclone) | 🔴 avoid | app | low | own folder |

### ElevenLabs

🔵 recommended · mcp · official vendor (ElevenLabs)

Text-to-speech, voice design and cloning, music, sound effects, transcription; image and video generation.

| | |
| --- | --- |
| Use when | Voice-over, music or sound for any media project. |
| Context cost | medium |
| Writes to | none |
| Paid | yes |
| Needs your own machine | no |
| Notes | Uses account credits; voice cloning is a paid call. |
| Source | <https://elevenlabs.io/mcp> |

```text
claude mcp add --transport http elevenlabs https://api.elevenlabs.io/v1/mcp
# then /mcp to sign in; companion skills: npx skills add elevenlabs/skills
```

<sub>Evidence: [1](https://elevenlabs.io/.well-known/mcp) · [2](https://elevenlabs.io/docs/eleven-api/resources/mcp-server)</sub>

### ffmpeg-skill

🔵 recommended · skill · community (kajisho5)

Local FFmpeg editing that checks its own output; templates for TikTok, Reels, Shorts, YouTube, podcast.

| | |
| --- | --- |
| Use when | Cutting, converting or exporting existing footage. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Requires | FFmpeg |
| Source | <https://github.com/kajisho5/ffmpeg-skill> |

```text
npx ffmpeg-skill
```

<sub>Evidence: [1](https://raw.githubusercontent.com/kajisho5/ffmpeg-skill/main/README.md)</sub>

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

### Manim skills

🔵 recommended · skill · community (adithya-s-k) · ★ 1.5k (2026-12)

Three skills for maths and science animation: planning the scenes, then writing Manim code for either Manim Community or ManimGL.

| | |
| --- | --- |
| Use when | Maths, physics or algorithm explainers in the 3Blue1Brown style. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Requires | Manim, FFmpeg |
| Notes | Manim Community and ManimGL are not compatible; pick one before writing code. MIT. |
| Source | <https://github.com/adithya-s-k/manim_skill> |

```text
npx skills add adithya-s-k/manim_skill
```

<sub>Evidence: [1](https://github.com/adithya-s-k/manim_skill)</sub>

### Remotion

🔵 recommended · plugin · official vendor (Remotion)

Video as React components rendered to MP4; the official skills teach correct frame maths.

| | |
| --- | --- |
| Use when | React teams, or projects already on Remotion. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | Node.js |
| Conflicts with | hyperframes |
| Notes | Remotion has its own licence terms for companies. |
| Source | <https://github.com/remotion-dev/claude-code-plugin> |

```text
claude plugin marketplace add remotion-dev/claude-code-plugin
claude plugin install remotion@remotion
```

<sub>Evidence: [1](https://www.tella.com/blog/how-to-use-remotion-agent-skills-with-claude-code)</sub>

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

### Claude Shorts

🟡 situational · skill · community (AgriciDaniel)

Long video in, platform-ready Shorts/TikTok/Reels clips out.

| | |
| --- | --- |
| Use when | Repurposing long videos or podcasts into clips. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Requires | FFmpeg, Python |
| Conflicts with | ghost-editor |
| Source | <https://github.com/AgriciDaniel/claude-shorts> |

```text
npx skills add https://github.com/AgriciDaniel/claude-shorts
```

<sub>Evidence: [1](https://skillselion.com/skills/AgriciDaniel/claude-shorts)</sub>

### claude-code-video-toolkit

🟡 situational · template · community (digitalsamba)

End-to-end production repo — Remotion, ElevenLabs, FFmpeg, MoviePy, AI image/music/video skills, YouTube upload.

| | |
| --- | --- |
| Use when | Starting a dedicated video-production workspace from scratch. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/digitalsamba/claude-code-video-toolkit> |

```text
git clone https://github.com/digitalsamba/claude-code-video-toolkit.git && cd claude-code-video-toolkit && claude
# inside Claude Code: /setup then /video
```

<sub>Evidence: [1](https://github.com/digitalsamba/claude-code-video-toolkit)</sub>

### CoDesign (IMG.LY)

🟡 situational · plugin · official vendor (IMG.LY)

Editable designs (not flat images); keeps InDesign, Photoshop, PowerPoint and PDF editable; print PDFs with CMYK and bleed.

| | |
| --- | --- |
| Use when | Print-ready or layered design files. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Source | <https://claude.com/plugins> |

```text
# Anthropic Directory: /plugin → Discover → CoDesign
```

<sub>Evidence: [1](https://claude.com/plugins)</sub>

### fal MCP

🟡 situational · mcp · official vendor (fal)

Hundreds of image, video, audio and 3D models through one server.

| | |
| --- | --- |
| Use when | Generated assets from many models; set a spending limit first. |
| Context cost | medium |
| Writes to | none |
| Paid | yes |
| Needs your own machine | no |
| Source | <https://fal.ai> |

```text
# remote server https://mcp.fal.ai/mcp-relay (OAuth)
```

<sub>Evidence: [1](https://mcpplaygroundonline.com/blog/image-mcp-servers)</sub>

### Ghost Editor

🟡 situational · skill · community (kurbaitaev)

Raw talking-head take in, captioned vertical reel with B-roll and motion graphics out.

| | |
| --- | --- |
| Use when | Short-form talking-head content. |
| Context cost | low |
| Writes to | own folder |
| Paid | optional |
| Needs your own machine | no |
| Requires | HyperFrames, Optional Gemini key for B-roll checks |
| Conflicts with | claude-shorts |
| Notes | B-roll checking sends frames to Google. |
| Source | <https://github.com/kurbaitaev/ghost-editor> |

```text
git clone https://github.com/kurbaitaev/ghost-editor ~/.claude/skills/ghost-editor
```

<sub>Evidence: [1](https://alphasignal.ai/repo/ghost-editor-turns-claude-code-into-an-automated-short-form-video-studio) · [2](https://skillsllm.com/skill/ghost-editor)</sub>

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

### Whisper

🟡 situational · cli · official vendor (OpenAI)

Local speech-to-text for transcripts and subtitles.

| | |
| --- | --- |
| Use when | Transcripts or captions; skip if a video skill already bundles it. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/openai/whisper> |

```text
pip install openai-whisper
```

<sub>Evidence: [1](https://github.com/openai/whisper)</sub>

### yt-dlp

🟡 situational · cli · community (yt-dlp)

Downloads video and audio from YouTube and many other sites.

| | |
| --- | --- |
| Use when | Working with footage you own or have rights to. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/yt-dlp/yt-dlp> |

```text
pip install yt-dlp
```

<sub>Evidence: [1](https://github.com/yt-dlp/yt-dlp)</sub>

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

### MotionClone

🔴 avoid · app · community (blixvip)

Rebuilds a reference video as an editable HyperFrames project.

| | |
| --- | --- |
| Avoid when | Its launcher expects a Codex login and PowerShell; not packaged for Claude Code. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Source | <https://github.com/blixvip/MotionClone> |

<sub>Evidence: [1](https://skillsllm.com/skill/motionclone)</sub>
