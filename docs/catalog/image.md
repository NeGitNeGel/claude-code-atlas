# Image generation and graphic design

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-23 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [CoDesign (IMG.LY)](#codesign-imgly) | 🟡 situational | plugin | medium | own folder |
| [fal MCP](#fal-mcp) | 🟡 situational | mcp | medium | none |
| [Figma](#figma) | 🟡 situational | plugin | medium | none |
| [Nano Banana MCP (Gemini images)](#nano-banana-mcp-gemini-images) | 🟡 situational | mcp | medium | none |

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

### Figma

🟡 situational · plugin · official vendor (Figma)

Reads Figma designs and turns them into code.

| | |
| --- | --- |
| Use when | The design lives in Figma. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install figma@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### Nano Banana MCP (Gemini images)

🟡 situational · mcp · community (community (several implementations))

Image generation and editing with Google's Gemini image models.

| | |
| --- | --- |
| Use when | You already pay for the Gemini API. |
| Context cost | medium |
| Writes to | none |
| Paid | yes |
| Needs your own machine | no |
| Source | <https://mcpservers.org/servers/petrkindlmann/nano-banana-mcp> |

```text
claude mcp add nano-banana --scope user --env GEMINI_API_KEY=... -- node /path/to/nano-banana-mcp/index.js
```

<sub>Evidence: [1](https://mcpservers.org/servers/petrkindlmann/nano-banana-mcp)</sub>
