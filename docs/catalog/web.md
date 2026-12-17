# Web apps, backends and deployment

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-17 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Playwright](#playwright) | 🔵 recommended | plugin | medium | none |
| [AI Website Cloner Template](#ai-website-cloner-template) | 🟡 situational | template | medium | project files |
| [Backend Design](#backend-design) | 🟡 situational | plugin | medium | settings / hooks / CLAUDE.md |
| [Chrome DevTools MCP](#chrome-devtools-mcp) | 🟡 situational | mcp | medium | none |
| [Cloudflare MCP servers](#cloudflare-mcp-servers) | 🟡 situational | mcp | medium | none |
| [Firebase](#firebase) | 🟡 situational | plugin | medium | none |
| [Scrolltide AI Studio](#scrolltide-ai-studio) | 🟡 situational | plugin | low | project files |
| [Sentry](#sentry) | 🟡 situational | plugin | medium | none |
| [Stripe](#stripe) | 🟡 situational | mcp | medium | none |
| [Supabase](#supabase) | 🟡 situational | plugin | medium | none |
| [Vercel](#vercel) | 🟡 situational | plugin | medium | none |
| [webapp-testing (Anthropic example skill)](#webapp-testing-anthropic-example-skill) | 🟡 situational | skill | low | none |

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

### AI Website Cloner Template

🟡 situational · template · community (JCodesMore)

Rebuilds a site from its URL as a Next.js app with `/clone-website`.

| | |
| --- | --- |
| Use when | Migrating or rebuilding a site you own. |
| Avoid when | Copying someone else's site — copyright and trademark risk. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/JCodesMore/ai-website-cloner-template> |

```text
# create a repo from the template, then: npm install && claude --chrome
```

<sub>Evidence: [1](https://raw.githubusercontent.com/JCodesMore/ai-website-cloner-template/master/README.md)</sub>

### Backend Design

🟡 situational · plugin · community (sheitabrk)

Senior-backend disciplines — data modelling, migrations, idempotency, observability, auth, query and testing habits.

| | |
| --- | --- |
| Use when | Building APIs, workers or data pipelines without an experienced backend reviewer. |
| Context cost | medium |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Notes | Ships a PreToolUse hook. |
| Source | <https://claude.com/plugins> |

```text
# Anthropic Directory: /plugin → Discover → Backend Design
```

<sub>Evidence: [1](https://claude.com/plugins)</sub>

### Chrome DevTools MCP

🟡 situational · mcp · official vendor (Google Chrome)

Console, network and performance debugging in Chrome; complements Playwright.

| | |
| --- | --- |
| Use when | Debugging runtime errors or performance in a web app. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/ChromeDevTools/chrome-devtools-mcp> |

```text
claude mcp add chrome-devtools -- npx chrome-devtools-mcp@latest
```

<sub>Evidence: [1](https://dupple.com/learn/best-mcp-servers-claude-code.md)</sub>

### Cloudflare MCP servers

🟡 situational · mcp · official vendor (Cloudflare)

Remote, OAuth-secured servers split by product area (Workers, DNS, R2…).

| | |
| --- | --- |
| Use when | The project runs on Cloudflare. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/cloudflare/mcp-server-cloudflare> |

```text
# pick the product server you need from Cloudflare's MCP catalog
```

<sub>Evidence: [1](https://scrimba.com/articles/best-mcp-servers-for-developers-2026/)</sub>

### Firebase

🟡 situational · plugin · official vendor (Google)

Manage a Firebase project.

| | |
| --- | --- |
| Use when | The app's backend is Firebase. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install firebase@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### Scrolltide AI Studio

🟡 situational · plugin · community (scrolltide)

Nine scroll-driven site templates (scroll films, parallax, WebGL gradients, self-drawing SVG) checked at scroll checkpoints.

| | |
| --- | --- |
| Use when | A scroll-driven landing or product page. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/scrolltide/ai-studio-skill> |

```text
/plugin marketplace add scrolltide/ai-studio-skill
/plugin install ai-studio@scrolltide
```

<sub>Evidence: [1](https://alphasignal.ai/repo/scrolltide-gives-claude-a-tested-path-to-cinematic-scroll-sites) · [2](https://skillsllm.com/skill/ai-studio-skill)</sub>

### Sentry

🟡 situational · plugin · official vendor (Sentry)

Production errors and traces inside the session.

| | |
| --- | --- |
| Use when | The app already reports to Sentry. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install sentry@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### Stripe

🟡 situational · mcp · official vendor (Stripe)

Payments, customers and subscriptions.

| | |
| --- | --- |
| Use when | The product takes payments through Stripe. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | Use a test-mode key while developing. |
| Source | <https://docs.stripe.com/mcp> |

```text
claude mcp add --transport http stripe https://mcp.stripe.com
```

<sub>Evidence: [1](https://dev.to/jennyouyang/best-mcp-servers-for-claude-code-replace-your-workflow-keep-your-brain-401l)</sub>

### Supabase

🟡 situational · plugin · official vendor (Supabase)

Tables, migrations, SQL, logs and edge functions for a Supabase project.

| | |
| --- | --- |
| Use when | The app's backend is Supabase. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | Connect read-only and to one project unless writes are needed. |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install supabase@claude-plugins-official
# safer: claude mcp add --scope project --transport http supabase "https://mcp.supabase.com/mcp?project_ref=REF&read_only=true"
```

<sub>Evidence: [1](https://levelup.gitconnected.com/best-mcp-servers-for-claude-code-9b973ffc446b)</sub>

### Vercel

🟡 situational · plugin · official vendor (Vercel)

Deployments, logs, domains and environment variables.

| | |
| --- | --- |
| Use when | The site deploys to Vercel. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install vercel@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### webapp-testing (Anthropic example skill)

🟡 situational · skill · Anthropic (Anthropic)

Tests a local web application with Playwright scripts.

| | |
| --- | --- |
| Use when | You want scripted local checks without an MCP server. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/skills> |

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

<sub>Evidence: [1](https://github.com/anthropics/skills)</sub>
