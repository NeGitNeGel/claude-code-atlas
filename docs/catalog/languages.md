# Languages and frameworks

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-25 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [.NET skills](#net-skills) | 🔵 recommended | collection | low | none |
| [Angular skills](#angular-skills) | 🔵 recommended | skill | low | none |
| [Dart skills](#dart-skills) | 🔵 recommended | skill | low | none |
| [Laravel Boost](#laravel-boost) | 🔵 recommended | mcp | medium | settings / hooks / CLAUDE.md |
| [Svelte plugin](#svelte-plugin) | 🔵 recommended | plugin | medium | none |
| [Vue skills](#vue-skills) | 🔵 recommended | plugin | low | none |
| [WordPress agent skills](#wordpress-agent-skills) | 🔵 recommended | skill | low | none |
| [Anthony Fu skills](#anthony-fu-skills) | 🧺 cherry-pick | collection | low | none |
| [cc-skills-golang](#cc-skills-golang) | 🧺 cherry-pick | collection | low | none |

### .NET skills

🔵 recommended · collection · official vendor (Microsoft (.NET)) · ★ 6.6k (2026-12)

98 skills in 16 plugins for C#, ASP.NET Core, Blazor, MAUI, MSBuild, diagnostics, testing and upgrades.

| | |
| --- | --- |
| Use when | .NET and C# projects. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Start with `dotnet`, then add only the plugin for your workload, such as dotnet-aspnetcore. MIT. |
| Source | <https://github.com/dotnet/skills> |

```text
/plugin marketplace add dotnet/skills
/plugin install dotnet@dotnet-agent-skills
```

<sub>Evidence: [1](https://github.com/dotnet/skills)</sub>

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

### Dart skills

🔵 recommended · skill · official vendor (Dart team (Google)) · ★ 575 (2026-12)

Official Dart tasks: unit tests, mocks, coverage, static analysis, FFI and dependency conflicts.

| | |
| --- | --- |
| Use when | Dart or Flutter projects. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | BSD 3-Clause. |
| Source | <https://github.com/dart-lang/skills> |

```text
npx skills add dart-lang/skills -a claude-code
```

<sub>Evidence: [1](https://github.com/dart-lang/skills)</sub>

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

### cc-skills-golang

🧺 cherry-pick · collection · community (Samuel Berthe) · ★ 4.2k (2026-12)

46 Go skills: error handling, concurrency, context, benchmarks, gopls, CLI design and popular libraries.

| | |
| --- | --- |
| Use when | Go projects. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Some skills cover the author's own libraries. MIT. |
| Source | <https://github.com/samber/cc-skills-golang> |

```text
npx skills add https://github.com/samber/cc-skills-golang --skill golang-error-handling golang-concurrency -a claude-code
```

<sub>Evidence: [1](https://github.com/samber/cc-skills-golang)</sub>
