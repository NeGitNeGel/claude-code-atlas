# Web research and scraping

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-18 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Firecrawl](#firecrawl) | 🔵 recommended | plugin | medium | none |
| [Playwright](#playwright) | 🔵 recommended | plugin | medium | none |
| [Exa](#exa) | 🟡 situational | mcp | medium | none |
| [yt-dlp](#yt-dlp) | 🟡 situational | cli | low | none |

### Firecrawl

🔵 recommended · plugin · official vendor (Firecrawl)

Search, scrape, crawl, extract, page-change monitoring, autonomous research.

| | |
| --- | --- |
| Use when | JavaScript-heavy pages, whole-site crawls, structured extraction. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/firecrawl/firecrawl-mcp-server> |

```text
claude mcp add firecrawl -e FIRECRAWL_API_KEY=... -- npx -y firecrawl-mcp
```

<sub>Evidence: [1](https://docs.firecrawl.dev/developer-guides/mcp-setup-guides/claude-code)</sub>

### Playwright

🔵 recommended · plugin · official vendor (Microsoft)

Drives a real browser — navigate, click, fill forms, screenshot, assert.

| | |
| --- | --- |
| Use when | Any web UI that must be checked in a browser; end-to-end tests. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/microsoft/playwright> |

```text
/plugin install playwright@claude-plugins-official
# or: claude mcp add playwright npx @playwright/mcp@latest
```

<sub>Evidence: [1](https://composio.dev/content/best-mcp-servers-claude-code-codex)</sub>

### Exa

🟡 situational · mcp · official vendor (Exa)

Semantic web search and page fetch.

| | |
| --- | --- |
| Use when | Research that needs meaning-based search beyond the built-in web search. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/exa-labs/exa-mcp-server> |

```text
# remote server https://mcp.exa.ai/mcp
```

<sub>Evidence: [1](https://developertoolkit.ai/en/ecosystem/mcp/web-research-mcp.md)</sub>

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
