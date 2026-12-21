# Catalog schema

`catalog/catalog.yaml` is the single source of truth. Category pages, the starter-kit page, the README tables and the copy bundled with the `stack-atlas` plugin are generated from it by `scripts/build.py`. `scripts/validate.py` enforces every rule below.

## Tool entry

| Field | Required | Values | Meaning |
| --- | --- | --- | --- |
| `id` | yes | kebab-case, unique | Stable key used by kits and `conflicts`. |
| `name` | yes | text | Display name. |
| `kind` | yes | `plugin` `skill` `mcp` `cli` `template` `collection` `app` `library` | What it is. `template` = a repo you start a project from. `app` = separate software. `library` = a project dependency. |
| `categories` | yes | ids from `categories:` | First one is the primary category. |
| `maintainer` | yes | `anthropic` `vendor` `community` | `vendor` = the company behind the product the tool controls. |
| `author` | no | text | Person or company. |
| `source` | yes | URL | The repository or official page. |
| `stars` | no | `"<count> (YYYY-MM)"` | GitHub stars with the month they were read. Use a whole number or a count abbreviated with `k` or `M`, then a space and the month (01–12). Examples: `950 (2026-12)`, `12.3k (2026-12)`, `1.2M (2026-12)`. |
| `summary` | yes | ≤ 220 chars | What it does, concretely. No adjectives without a fact. |
| `install` | yes | list of commands | Exact commands; comments start with `#`. Empty list if there is nothing to install. |
| `requires` | no | list | Binaries, hardware, accounts, running apps. |
| `context_cost` | yes | `low` `medium` `high` | By mechanism — see below. |
| `file_impact` | yes | `none` `own-folder` `project-config` `project-files` | The most it writes. `project-config` = settings, hooks or CLAUDE.md. |
| `paid` | yes | `true` `false` `optional` | `optional` = free tier or BYO key. |
| `runs_on_user_machine` | yes | bool | Needs the user's computer, a GPU or a running desktop app. |
| `verdict` | yes | `core` `recommended` `situational` `cherry-pick` `avoid` `dependency` | See the [decision framework](decision-framework.md). |
| `use_when` | for core/recommended/situational | text | The project condition that justifies installing. |
| `avoid_when` | for avoid | text | Why not, and what to use instead. |
| `conflicts` | no | list of ids | Tools that do the same job. Must be listed on both sides. |
| `notes` | no | text | Side effects, measured results, caveats. |
| `evidence` | yes | list of URLs | Pages that support the entry. Prefer the repo, vendor docs and independent tests. |

## Plain wording for the plugin (`catalog/plugin-wording.yaml`)

Optional. The plugin directory refuses certain words inside plugin files, such as install steps, commands and names of settings files. This file maps a tool id to replacement text for the copy bundled with the plugin. A field that contains a refused word and has no replacement is left out of the bundled copy and named in `left_out`. The pages in `docs/` always use the full text.

## Context cost, by mechanism

These are classifications of *how* a tool reaches the context window, not measured token counts.

- **low** — nothing is loaded until the tool is invoked: on-demand skills, CLIs the agent calls when needed, MCP servers with a handful of tools.
- **medium** — something is always visible: an MCP server with many tool definitions, or a skill whose `SKILL.md` stays in context once loaded.
- **high** — something runs or is injected on every turn or every tool call: always-on modes, hooks on every call, project templates with dozens of agents.

When an independent measurement exists, put it in `notes` with its source in `evidence`.

## Kit entry (`catalog/kits.yaml`)

| Field | Meaning |
| --- | --- |
| `id`, `name`, `for` | Identity and one-line description of the project type. |
| `install` | Tool ids installed by default. Must not contain an `avoid` tool or two conflicting tools. |
| `add_if` | List of `{when, add}` — tools added only when the condition holds. |
| `skip` | Tools people often add that this kit deliberately leaves out. |
