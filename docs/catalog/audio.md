# Voice, music and sound

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-23 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [ElevenLabs](#elevenlabs) | 🔵 recommended | mcp | medium | none |
| [ffmpeg-skill](#ffmpeg-skill) | 🔵 recommended | skill | low | own folder |
| [LiveKit skills](#livekit-skills) | 🔵 recommended | plugin | low | none |
| [ACE-Step 1.5](#ace-step-15) | 🟡 situational | library | low | none |
| [claude-code-video-toolkit](#claude-code-video-toolkit) | 🟡 situational | template | medium | project files |
| [fal MCP](#fal-mcp) | 🟡 situational | mcp | medium | none |
| [NVIDIA Audio2Face-3D](#nvidia-audio2face-3d) | 🟡 situational | library | low | none |
| [Whisper](#whisper) | 🟡 situational | cli | low | none |
| [librosa](#librosa) | 📦 dependency | library | low | project files |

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

### LiveKit skills

🔵 recommended · plugin · official vendor (LiveKit) · ★ 90 (2026-12)

Build, debug, simulate and evaluate real-time voice agents on LiveKit.

| | |
| --- | --- |
| Use when | The product is a real-time voice or video agent on LiveKit. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | MIT. |
| Source | <https://github.com/livekit/agent-skills> |

```text
/plugin marketplace add livekit/agent-skills
/plugin install livekit@livekit
```

<sub>Evidence: [1](https://github.com/livekit/agent-skills)</sub>

### ACE-Step 1.5

🟡 situational · library · community (ACE-Music) · ★ 15.5k (2026-12)

Local text-to-music — 10 s to 10 min, lyrics in 50+ languages, covers, stem separation, LoRA training.

| | |
| --- | --- |
| Use when | Free, local music generation on a machine with a GPU. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Requires | GPU recommended (runs under 4 GB VRAM; 24 GB+ for best quality), Python 3.11–3.12 |
| Source | <https://github.com/ACE-Music/ACE-Step-1.5> |

```text
# clone the repo; Python 3.11–3.12
```

<sub>Evidence: [1](https://github.com/ACE-Music/ACE-Step-1.5)</sub>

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
