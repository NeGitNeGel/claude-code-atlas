# Web apps, backends and deployment

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Angular skills](#angular-skills) | 🔵 recommended | skill | low | none |
| [Auth0 skills](#auth0-skills) | 🔵 recommended | plugin | low | none |
| [Clerk skills](#clerk-skills) | 🔵 recommended | plugin | medium | none |
| [Laravel Boost](#laravel-boost) | 🔵 recommended | mcp | medium | settings / hooks / CLAUDE.md |
| [Netlify skills](#netlify-skills) | 🔵 recommended | plugin | medium | none |
| [Playwright](#playwright) | 🔵 recommended | plugin | medium | none |
| [Resend skills](#resend-skills) | 🔵 recommended | plugin | low | none |
| [Supabase agent skills](#supabase-agent-skills) | 🔵 recommended | skill | low | none |
| [Svelte plugin](#svelte-plugin) | 🔵 recommended | plugin | medium | none |
| [Temporal developer skill](#temporal-developer-skill) | 🔵 recommended | skill | low | none |
| [Vercel agent-skills](#vercel-agent-skills) | 🔵 recommended | skill | low | none |
| [Vue skills](#vue-skills) | 🔵 recommended | plugin | low | none |
| [Web Quality Skills](#web-quality-skills) | 🔵 recommended | skill | low | none |
| [WordPress agent skills](#wordpress-agent-skills) | 🔵 recommended | skill | low | none |
| [agent-browser (Vercel)](#agent-browser-vercel) | 🟡 situational | cli | low | none |
| [AI Website Cloner Template](#ai-website-cloner-template) | 🟡 situational | template | medium | project files |
| [Backend Design](#backend-design) | 🟡 situational | plugin | medium | settings / hooks / CLAUDE.md |
| [Chrome DevTools MCP](#chrome-devtools-mcp) | 🟡 situational | mcp | medium | none |
| [Cloudflare MCP servers](#cloudflare-mcp-servers) | 🟡 situational | mcp | medium | none |
| [Craft Anything](#craft-anything) | 🟡 situational | app | medium | project files |
| [Firebase](#firebase) | 🟡 situational | plugin | medium | none |
| [flare-redact](#flare-redact) | 🟡 situational | library | low | project files |
| [modern-web-guidance](#modern-web-guidance) | 🟡 situational | plugin | low | none |
| [Playwright CLI](#playwright-cli) | 🟡 situational | cli | low | own folder |
| [Scrolltide AI Studio](#scrolltide-ai-studio) | 🟡 situational | plugin | low | project files |
| [Sentry](#sentry) | 🟡 situational | plugin | medium | none |
| [shadcn/ui skill](#shadcnui-skill) | 🟡 situational | skill | medium | project files |
| [Stripe](#stripe) | 🟡 situational | mcp | medium | none |
| [Supabase](#supabase) | 🟡 situational | plugin | medium | none |
| [Vercel](#vercel) | 🟡 situational | plugin | medium | none |
| [webapp-testing (Anthropic example skill)](#webapp-testing-anthropic-example-skill) | 🟡 situational | skill | low | none |
| [Anthony Fu skills](#anthony-fu-skills) | 🧺 cherry-pick | collection | low | none |

### Angular skills

🔵 recommended · skill · official vendor (Angular team (Google)) · ★ 753 (2026-12)

Creates and extends Angular apps with current patterns: signals, forms, routing, SSR, accessibility and testing.

| | |
| --- | --- |
| Use when | Angular projects. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Generated from the angular/angular repository. The skills repository itself carries no licence file. |
| Source | <https://github.com/angular/skills> |

```text
npx skills add https://github.com/angular/skills -a claude-code
```

<sub>Evidence: [1](https://github.com/angular/skills)</sub>

### Auth0 skills

🔵 recommended · plugin · official vendor (Auth0) · ★ 61 (2026-12)

Adds Auth0 login to web, mobile and API projects following the vendor's current SDKs.

| | |
| --- | --- |
| Use when | The app uses Auth0. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | an Auth0 tenant |
| Notes | Apache 2.0. |
| Source | <https://github.com/auth0/agent-skills> |

```text
/plugin install auth0@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/auth0/agent-skills)</sub>

### Clerk skills

🔵 recommended · plugin · official vendor (Clerk) · ★ 97 (2026-12)

Clerk authentication by framework: setup, custom UI, organisations, billing, webhooks and migration.

| | |
| --- | --- |
| Use when | The app uses Clerk for sign-in. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Clerk account |
| Notes | Bundles an MCP server. MIT. |
| Source | <https://github.com/clerk/skills> |

```text
/plugin marketplace add clerk/skills
/plugin install clerk@clerk-skills
```

<sub>Evidence: [1](https://github.com/clerk/skills)</sub>

### Laravel Boost

🔵 recommended · mcp · official vendor (Laravel) · ★ 3.7k (2026-12)

Laravel-aware MCP server and skills: Artisan, Eloquent, routes, logs and version-matched documentation.

| | |
| --- | --- |
| Use when | Laravel projects. |
| Context cost | medium |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | yes |
| Requires | PHP, a Laravel app |
| Notes | `boost:install` writes guideline and skill files into the project. MIT. |
| Source | <https://github.com/laravel/boost> |

```text
composer require laravel/boost --dev
php artisan boost:install
```

<sub>Evidence: [1](https://github.com/laravel/boost) · [2](https://github.com/anthropics/claude-plugins-official)</sub>

### Netlify skills

🔵 recommended · plugin · official vendor (Netlify) · ★ 63 (2026-12)

Netlify functions, edge functions, forms, blobs, database, identity, caching and deploys.

| | |
| --- | --- |
| Use when | The site is hosted on Netlify. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Netlify account |
| Notes | Bundles MCP configuration. MIT. |
| Source | <https://github.com/netlify/context-and-tools> |

```text
/plugin install netlify-skills@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/netlify/context-and-tools)</sub>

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

### Resend skills

🔵 recommended · plugin · official vendor (Resend) · ★ 226 (2026-12)

Transactional email: Resend API, React Email templates, deliverability practices and inbound mail for agents.

| | |
| --- | --- |
| Use when | The app sends email through Resend. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Resend API key |
| Notes | MIT. |
| Source | <https://github.com/resend/resend-skills> |

```text
/plugin install resend@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/resend/resend-skills)</sub>

### Supabase agent skills

🔵 recommended · skill · official vendor (Supabase) · ★ 3.3k (2026-12)

Postgres best practices and Supabase development guidance as on-demand skills.

| | |
| --- | --- |
| Use when | Postgres schema or query work, on Supabase or elsewhere. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Guidance only; the `supabase` plugin connects to a live project. MIT. |
| Source | <https://github.com/supabase/agent-skills> |

```text
/plugin marketplace add supabase/agent-skills
/plugin install postgres-best-practices@supabase-agent-skills
```

<sub>Evidence: [1](https://github.com/supabase/agent-skills)</sub>

### Svelte plugin

🔵 recommended · plugin · official vendor (Svelte team) · ★ 353 (2026-12)

Official Svelte 5 and SvelteKit documentation server plus skills for writing and checking components.

| | |
| --- | --- |
| Use when | Svelte or SvelteKit projects. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Includes an MCP server. MIT. |
| Source | <https://github.com/sveltejs/ai-tools> |

```text
/plugin marketplace add sveltejs/ai-tools
/plugin install svelte
```

<sub>Evidence: [1](https://github.com/sveltejs/ai-tools)</sub>

### Temporal developer skill

🔵 recommended · skill · official vendor (Temporal) · ★ 248 (2026-12)

Guidance for writing durable workflows, activities and workers with Temporal SDKs.

| | |
| --- | --- |
| Use when | The backend uses Temporal. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | MIT. |
| Source | <https://github.com/temporalio/skill-temporal-developer> |

```text
npx skills add temporalio/skill-temporal-developer -a claude-code
```

<sub>Evidence: [1](https://github.com/temporalio/skill-temporal-developer)</sub>

### Vercel agent-skills

🔵 recommended · skill · official vendor (Vercel) · ★ 36.2k (2026-12)

React and Next.js performance rules, composition patterns, view transitions and a web interface guidelines review.

| | |
| --- | --- |
| Use when | Any React or Next.js project. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | The same repository holds react-native-skills, listed separately. MIT. |
| Source | <https://github.com/vercel-labs/agent-skills> |

```text
npx skills add vercel-labs/agent-skills --skill react-best-practices web-design-guidelines -a claude-code
```

<sub>Evidence: [1](https://github.com/vercel-labs/agent-skills)</sub>

### Vue skills

🔵 recommended · plugin · community (vuejs-ai) · ★ 3.5k (2026-12)

Vue 3 best practices, debugging, Pinia, Router and testing as separate plugins.

| | |
| --- | --- |
| Use when | Vue 3 projects. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Community-run, not the Vue core team's repository. MIT. |
| Source | <https://github.com/vuejs-ai/skills> |

```text
/plugin marketplace add vuejs-ai/skills
/plugin install vue-best-practices@vue-skills
```

<sub>Evidence: [1](https://github.com/vuejs-ai/skills)</sub>

### Web Quality Skills

🔵 recommended · skill · community (Addy Osmani) · ★ 3.3k (2026-12)

Six skills for performance, Core Web Vitals, accessibility, SEO and best practices, based on Lighthouse audits.

| | |
| --- | --- |
| Use when | A public website that must load fast and pass accessibility checks. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | MIT. |
| Source | <https://github.com/addyosmani/web-quality-skills> |

```text
/plugin marketplace add addyosmani/web-quality-skills
/plugin install web-quality-skills@addy-web-quality-skills
```

<sub>Evidence: [1](https://github.com/addyosmani/web-quality-skills)</sub>

### WordPress agent skills

🔵 recommended · skill · official vendor (WordPress) · ★ 2.5k (2026-12)

20 skills for blocks, block themes, plugins, the REST and Interactivity APIs, performance and Playground.

| | |
| --- | --- |
| Use when | WordPress plugins, themes or block development. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Choose by task with --skill; `--list` shows them all. |
| Source | <https://github.com/WordPress/agent-skills> |

```text
npx skills add WordPress/agent-skills --skill wp-block-development wp-plugin-development -a claude-code
```

<sub>Evidence: [1](https://github.com/WordPress/agent-skills)</sub>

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

### modern-web-guidance

🟡 situational · plugin · official vendor (Google Chrome)

Keeps the agent current on modern HTML, CSS and browser APIs so it stops writing outdated workarounds.

| | |
| --- | --- |
| Use when | Front-end work that should use current browser features. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/GoogleChrome/modern-web-guidance> |

```text
/plugin install modern-web-guidance@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/GoogleChrome/modern-web-guidance) · [2](https://github.com/anthropics/claude-plugins-official)</sub>

### Playwright CLI

🟡 situational · cli · official vendor (Microsoft) · ★ 16.1k (2026-12)

Browser automation as shell commands with an on-demand skill, instead of an always-loaded MCP server.

| | |
| --- | --- |
| Use when | Browser testing where the Playwright MCP server's tool list costs too much context. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Requires | Node.js |
| Conflicts with | playwright, agent-browser |
| Notes | Same engine as the Playwright MCP entry; use one. Apache 2.0. |
| Source | <https://github.com/microsoft/playwright-cli> |

```text
npm install -g @playwright/cli@latest
playwright-cli install --skills=claude
```

<sub>Evidence: [1](https://github.com/microsoft/playwright-cli)</sub>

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

### shadcn/ui skill

🟡 situational · skill · official vendor (shadcn) · ★ 132k (2026-12)

Searches shadcn/ui registries for existing components before writing custom UI, adds them as source files, and applies the library's composition, form, styling and theming rules.

| | |
| --- | --- |
| Use when | The interface is built with shadcn/ui, such as a dashboard or admin panel made of tables, charts, cards and forms. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | Node.js, a project that uses shadcn/ui, or a new one created with its CLI |
| Notes | When it loads, the skill runs the latest shadcn CLI to read the project's setup, and it pre-approves that CLI's commands. It keeps components consistent but does not give the project a look of its own: in one author's informal dashboard comparison the skill alone changed little, while a detailed brief and a brand file changed more. MIT. |
| Source | <https://github.com/shadcn-ui/ui> |

```text
npx skills add shadcn-ui/ui --skill shadcn -a claude-code
```

<sub>Evidence: [1](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/SKILL.md) · [2](https://ui.shadcn.com/docs/skills) · [3](https://dorukyalcinsoy.com/blog/claude-ile-panel-yapma/)</sub>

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

### Anthony Fu skills

🧺 cherry-pick · collection · community (Anthony Fu) · ★ 6.2k (2026-12)

Skills for Vite, Vitest, Nuxt, Nitro, UnoCSS, VitePress and pnpm, plus the author's own conventions.

| | |
| --- | --- |
| Use when | Projects built on the Vite and Nuxt toolchain. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Skip the antfu-* skills unless you share his conventions. MIT. |
| Source | <https://github.com/antfu/skills> |

```text
npx skills add antfu/skills --skill vite vitest nuxt -a claude-code
```

<sub>Evidence: [1](https://github.com/antfu/skills)</sub>
