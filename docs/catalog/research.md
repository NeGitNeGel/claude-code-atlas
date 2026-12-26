# Web research and scraping

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Firecrawl](#firecrawl) | 🔵 recommended | plugin | medium | none |
| [Playwright](#playwright) | 🔵 recommended | plugin | medium | none |
| [agent-browser (Vercel)](#agent-browser-vercel) | 🟡 situational | cli | low | none |
| [Exa](#exa) | 🟡 situational | mcp | medium | none |
| [last30days](#last30days) | 🟡 situational | skill | low | none |
| [yt-dlp](#yt-dlp) | 🟡 situational | cli | low | none |
| [Agent Reach](#agent-reach) | 🔴 avoid | cli | low | own folder |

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

<sub>Evidence: [1](https://github.com/firecrawl/firecrawl-mcp-server)</sub>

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
| Conflicts with | agent-browser, playwright-cli |
| Source | <https://github.com/microsoft/playwright> |

```text
/plugin install playwright@claude-plugins-official
# or: claude mcp add playwright npx @playwright/mcp@latest
```

<sub>Evidence: [1](https://composio.dev/content/best-mcp-servers-claude-code-codex)</sub>

### agent-browser (Vercel)

🟡 situational · cli · official vendor (Vercel) · ★ 56.6k (2026-12)

Browser CLI built for agents, with compact page snapshots and skills that load from the installed version.

| | |
| --- | --- |
| Use when | Repeated browser checks or exploratory QA from the shell. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Requires | Node.js, Chrome for Testing (downloaded on install) |
| Conflicts with | playwright, playwright-cli |
| Notes | Apache 2.0. |
| Source | <https://github.com/vercel-labs/agent-browser> |

```text
npm install -g agent-browser && agent-browser install
npx skills add vercel-labs/agent-browser -a claude-code
```

<sub>Evidence: [1](https://github.com/vercel-labs/agent-browser)</sub>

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

### last30days

🟡 situational · skill · community (Matt Van Horn) · ★ 86.5k (2026-12)

Researches what people said about a topic in the last 30 days across Reddit, Hacker News, YouTube, X and others, with engagement counts.

| | |
| --- | --- |
| Use when | Market, trend or product research that depends on recent discussion. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | yes |
| Requires | Python |
| Notes | Several sources work without a key. Searching as a logged-in user is optional and uses your browser session; decline it unless you need it. A preview mode shows what a run would read. MIT. |
| Source | <https://github.com/mvanhorn/last30days-skill> |

```text
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```

<sub>Evidence: [1](https://github.com/mvanhorn/last30days-skill)</sub>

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

### Agent Reach

🔴 avoid · cli · community (Neo Reid (Panniantong)) · ★ 124k (2026-12)

Read-only search and reading across the web, GitHub, YouTube, Reddit, LinkedIn, X, Instagram and Chinese platforms.

| | |
| --- | --- |
| Avoid when | Any account you care about. Its login channels copy site sessions from Chrome into an automated background browser, and its own README warns that platforms may restrict accounts used this way. Use last30days, Exa or Firecrawl, and yt-dlp for transcripts. |
| Context cost | low |
| Writes to | own folder |
| Paid | optional |
| Needs your own machine | yes |
| Requires | uv, optional: your own logins for Reddit, X, Instagram and similar sites |
| Notes | The channels that need no login (web, GitHub, YouTube) do not carry that risk, but other entries here already cover them. The project itself recommends a secondary account. The PyPI package of the same name is unrelated. MIT. |
| Source | <https://github.com/Panniantong/Agent-Reach> |

```text
uv tool install https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip
agent-reach setup
```

<sub>Evidence: [1](https://github.com/Panniantong/Agent-Reach/blob/main/docs/README_en.md) · [2](https://github.com/Panniantong/Agent-Reach/blob/main/agent_reach/runtime/session_reuse.py)</sub>
