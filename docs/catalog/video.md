# Video production and editing

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-22 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [ElevenLabs](#elevenlabs) | 🔵 recommended | mcp | medium | none |
| [ffmpeg-skill](#ffmpeg-skill) | 🔵 recommended | skill | low | own folder |
| [HyperFrames](#hyperframes) | 🔵 recommended | plugin | low | project files |
| [Remotion](#remotion) | 🔵 recommended | plugin | low | project files |
| [Claude Shorts](#claude-shorts) | 🟡 situational | skill | low | own folder |
| [claude-code-video-toolkit](#claude-code-video-toolkit) | 🟡 situational | template | medium | project files |
| [CoDesign (IMG.LY)](#codesign-imgly) | 🟡 situational | plugin | medium | own folder |
| [fal MCP](#fal-mcp) | 🟡 situational | mcp | medium | none |
| [Ghost Editor](#ghost-editor) | 🟡 situational | skill | low | own folder |
| [Whisper](#whisper) | 🟡 situational | cli | low | none |
| [yt-dlp](#yt-dlp) | 🟡 situational | cli | low | none |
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
