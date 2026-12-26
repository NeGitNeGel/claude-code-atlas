# UI design and front-end craft

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [frontend-design](#frontend-design) | 🔵 recommended | plugin | low | none |
| [Impeccable](#impeccable) | 🔵 recommended | plugin | medium | project files |
| [Vercel agent-skills](#vercel-agent-skills) | 🔵 recommended | skill | low | none |
| [21st MCP (formerly Magic MCP)](#21st-mcp-formerly-magic-mcp) | 🟡 situational | mcp | medium | project files |
| [AI Website Cloner Template](#ai-website-cloner-template) | 🟡 situational | template | medium | project files |
| [Archify](#archify) | 🟡 situational | skill | low | own folder |
| [Diagram Design](#diagram-design) | 🟡 situational | plugin | low | own folder |
| [draw.io skill](#drawio-skill) | 🟡 situational | skill | low | none |
| [Emil Kowalski skills](#emil-kowalski-skills) | 🟡 situational | skill | low | none |
| [Figma](#figma) | 🟡 situational | plugin | medium | none |
| [Frontend Slides](#frontend-slides) | 🟡 situational | plugin | low | own folder |
| [Hallmark](#hallmark) | 🟡 situational | skill | medium | project files |
| [Interfaces (Jakub Krehel)](#interfaces-jakub-krehel) | 🟡 situational | skill | low | none |
| [Magic UI MCP](#magic-ui-mcp) | 🟡 situational | mcp | medium | project files |
| [React Bits MCP](#react-bits-mcp) | 🟡 situational | mcp | medium | project files |
| [Refero](#refero) | 🟡 situational | mcp | medium | none |
| [shadcn/ui skill](#shadcnui-skill) | 🟡 situational | skill | medium | project files |
| [Stitch skills (Google Labs)](#stitch-skills-google-labs) | 🟡 situational | skill | medium | none |
| [taste (design DNA extractor)](#taste-design-dna-extractor) | 🟡 situational | skill | low | project files |
| [theme-factory (Anthropic example skill)](#theme-factory-anthropic-example-skill) | 🟡 situational | skill | low | none |
| [UI Craft](#ui-craft) | 🟡 situational | plugin | medium | own folder |
| [UI UX Pro Max](#ui-ux-pro-max) | 🟡 situational | plugin | medium | own folder |
| [Unslop (heydamir)](#unslop-heydamir) | 🟡 situational | plugin | medium | project files |
| [visual-explainer](#visual-explainer) | 🟡 situational | skill | low | own folder |
| [Open Design](#open-design) | 🧺 cherry-pick | collection | high | own folder |
| [taste-skill](#taste-skill) | 🔴 avoid | skill | medium | none |
| [unslop-anything](#unslop-anything) | 🔴 avoid | skill | medium | project files |

### frontend-design

🔵 recommended · plugin · Anthropic (Anthropic)

Pushes Claude toward distinctive, production-grade UI instead of generic output.

| | |
| --- | --- |
| Use when | A UI project where you want the lightest official option. |
| Avoid when | Impeccable is installed — it already contains an extended frontend-design. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | impeccable, ui-craft |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install frontend-design@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### Impeccable

🔵 recommended · plugin · community (Paul Bakaus) · ★ 121k (2026-12)

Builds on Anthropic's frontend-design with 24 commands (shape, critique, audit, polish…) and anti-pattern detection.

| | |
| --- | --- |
| Use when | Any project with a user interface. The default design skill — pick one design skill per project. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | frontend-design, hallmark, taste-skill, unslop-anything, interfaces-skills, ui-craft, unslop |
| Notes | `init` writes PRODUCT.md and `document` writes DESIGN.md; the SKILL.md stays in context once loaded. |
| Source | <https://github.com/pbakaus/impeccable> |

```text
/plugin marketplace add pbakaus/impeccable
/plugin install impeccable@impeccable
```

<sub>Evidence: [1](https://claudemarketplaces.com/plugins/pbakaus-impeccable/impeccable) · [2](https://www.claudepluginhub.com/skills/pbakaus-impeccable-plugin-skills/impeccable)</sub>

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

### 21st MCP (formerly Magic MCP)

🟡 situational · mcp · official vendor (21st.dev)

Search 12,000+ React/Tailwind components and install them into the project.

| | |
| --- | --- |
| Use when | React/Tailwind project that wants ready components. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | yes |
| Needs your own machine | no |
| Conflicts with | magic-ui-mcp |
| Notes | Needs an API key; installs require a membership. |
| Source | <https://github.com/21st-dev/magic-mcp> |

```text
npx @21st-dev/cli@latest init --client claude
```

<sub>Evidence: [1](https://21st.dev/mcp.md) · [2](https://21st.dev/blog/components-for-claude-code)</sub>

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

### Archify

🟡 situational · skill · community (tt-a1i)

Verifiable architecture, workflow and sequence diagrams compiled from a typed JSON spec.

| | |
| --- | --- |
| Use when | Documenting a real codebase's architecture. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Requires | Node.js |
| Conflicts with | diagram-design, drawio-skill |
| Source | <https://github.com/tt-a1i/archify> |

```text
npx skills add tt-a1i/archify -g
```

<sub>Evidence: [1](https://betterstack.com/community/guides/ai/archify-architecture/)</sub>

### Diagram Design

🟡 situational · plugin · community (Cathryn Lavery)

45 editorial diagram types as self-contained HTML/SVG, matched to your brand.

| | |
| --- | --- |
| Use when | Diagrams for docs, posts or slides. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | archify, drawio-skill |
| Source | <https://github.com/cathrynlavery/diagram-design> |

```text
/plugin marketplace add cathrynlavery/diagram-design
/plugin install diagram-design@diagram-design
```

<sub>Evidence: [1](https://raw.githubusercontent.com/cathrynlavery/diagram-design/HEAD/README.md)</sub>

### draw.io skill

🟡 situational · skill · community (Agents365-ai) · ★ 11.4k (2026-12)

Creates editable draw.io diagrams from descriptions, code, Terraform, Compose files or SQL.

| | |
| --- | --- |
| Use when | Diagrams that teammates will edit in draw.io. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | archify, diagram-design |
| Notes | jgraph, the maker of draw.io, publishes its own plugin at jgraph/drawio-mcp; compare first. MIT. |
| Source | <https://github.com/Agents365-ai/drawio-skill> |

```text
npx skills add Agents365-ai/drawio-skill -a claude-code
```

<sub>Evidence: [1](https://github.com/Agents365-ai/drawio-skill) · [2](https://github.com/jgraph/drawio-mcp)</sub>

### Emil Kowalski skills

🟡 situational · skill · community (Emil Kowalski)

Design-engineering and animation craft — curves, durations, reviews of motion code, Apple design principles.

| | |
| --- | --- |
| Use when | Polishing micro-interactions; works alongside Impeccable. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/emilkowalski/skills> |

```text
npx skills@latest add emilkowalski/skills
```

<sub>Evidence: [1](https://github.com/emilkowalski/skills) · [2](https://claudeskills.info/skills/emilkowalski/skills/)</sub>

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

### Frontend Slides

🟡 situational · plugin · community (zarazhangrui)

Single-file animated HTML presentations; converts PPTX.

| | |
| --- | --- |
| Use when | A talk that will be published as a web page. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/zarazhangrui/frontend-slides> |

```text
/plugin marketplace add https://github.com/zarazhangrui/frontend-slides
/plugin install frontend-slides@frontend-slides
```

<sub>Evidence: [1](https://github.com/zarazhangrui/frontend-slides)</sub>

### Hallmark

🟡 situational · skill · official vendor (Together AI (Nutlope))

Opinionated anti-generic design rules, 22 themes, design DNA from a URL or screenshot, read-only audit, redesign.

| | |
| --- | --- |
| Use when | Instead of Impeccable, when you want ready-made themes or to study a reference site. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | impeccable, ui-craft, unslop |
| Source | <https://github.com/Nutlope/hallmark> |

```text
npx skills add https://github.com/nutlope/hallmark --skill hallmark
```

<sub>Evidence: [1](https://github.com/Nutlope/hallmark) · [2](https://mcpservers.org/es/agent-skills/nutlope/hallmark)</sub>

### Interfaces (Jakub Krehel)

🟡 situational · skill · community (Jakub Krehel) · ★ 14.4k (2026-12)

17 focused interface skills: typography, colour, layout, motion, accessibility, writing and review.

| | |
| --- | --- |
| Use when | You want to improve one aspect of an interface instead of adopting a whole rule set. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | impeccable |
| Notes | MIT. |
| Source | <https://github.com/jakubkrehel/skills> |

```text
npx skills add jakubkrehel/skills --skill better-typography interface-review -a claude-code
```

<sub>Evidence: [1](https://github.com/jakubkrehel/skills)</sub>

### Magic UI MCP

🟡 situational · mcp · official vendor (Magic UI)

Catalogue of animated Magic UI components.

| | |
| --- | --- |
| Use when | React project using Magic UI. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | twentyfirst-mcp |
| Source | <https://www.npmjs.com/package/@magicuidesign/mcp> |

```text
npx @magicuidesign/cli@latest install claude
```

<sub>Evidence: [1](https://npmjs.com/package/@magicuidesign/mcp)</sub>

### React Bits MCP

🟡 situational · mcp · community (community)

Animations, backgrounds and text effects from React Bits.

| | |
| --- | --- |
| Use when | React project that wants React Bits effects. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Notes | Community-maintained, not by React Bits. |
| Source | <https://www.npmjs.com/package/reactbits-mcp-server> |

```text
# add the reactbits-mcp-server npm package as an MCP server
```

<sub>Evidence: [1](https://www.npmjs.com/package/reactbits-mcp-server)</sub>

### Refero

🟡 situational · mcp · official vendor (Refero)

Research-first design — real product styles, screens and flows as references before building.

| | |
| --- | --- |
| Use when | Product UI that should follow proven patterns from shipped apps. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/referodesign/refero_skill> |

```text
claude mcp add --transport http refero https://api.refero.design/mcp --header "Authorization: Bearer <token>"
```

<sub>Evidence: [1](https://github.com/referodesign/refero_skill)</sub>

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

### Stitch skills (Google Labs)

🟡 situational · skill · official vendor (Google Labs) · ★ 18.7k (2026-12)

Generates screens in Google Stitch, manages the design system and converts designs to React or React Native.

| | |
| --- | --- |
| Use when | You design screens in Google Stitch. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Requires | Stitch MCP server, a Stitch API key |
| Notes | Useless without the Stitch MCP server. Apache 2.0. |
| Source | <https://github.com/google-labs-code/stitch-skills> |

```text
npx skills add google-labs-code/stitch-skills --skill generate-design react-components -a claude-code
```

<sub>Evidence: [1](https://github.com/google-labs-code/stitch-skills)</sub>

### taste (design DNA extractor)

🟡 situational · skill · community (senlindesign)

Reverse-engineers a website's design tokens and the reasons behind them.

| | |
| --- | --- |
| Use when | Matching the feel of a reference site you are allowed to study. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Requires | Playwright MCP |
| Notes | Writes a CLAUDE.md section. |
| Source | <https://github.com/senlindesign/taste-skill> |

```text
git clone https://github.com/senlindesign/taste-skill ~/.claude/skills/taste
```

<sub>Evidence: [1](https://raw.githubusercontent.com/senlindesign/taste-skill/main/SKILL.md)</sub>

### theme-factory (Anthropic example skill)

🟡 situational · skill · Anthropic (Anthropic)

Applies one of 10 preset colour-and-font themes, or a newly generated one, to slides, documents, reports and HTML pages.

| | |
| --- | --- |
| Use when | Quickly giving a deck, report or one-off page a consistent look when there is no brand system. |
| Avoid when | The project already has a design system or brand guidelines — use those instead. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Ships inside the example-skills plugin, which installs 12 skills at once; on-demand skills cost little until used. Apache 2.0. |
| Source | <https://github.com/anthropics/skills/tree/main/skills/theme-factory> |

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

<sub>Evidence: [1](https://github.com/anthropics/skills/blob/main/skills/theme-factory/SKILL.md)</sub>

### UI Craft

🟡 situational · plugin · community (educlopez) · ★ 650 (2026-12)

Design-engineering skill with anti-slop rules, a craft checklist, 25 slash commands (build, animate, review, polish, audit), two review agents and an MCP quality-gate server.

| | |
| --- | --- |
| Use when | You want an approval bar and review agents for UI work, not just generation rules. |
| Avoid when | Another anti-slop design skill is already installed — the rule sets overlap. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | impeccable, frontend-design, hallmark, taste-skill, unslop-anything, unslop |
| Notes | The plugin also registers an MCP server (check_anti_slop, tokens_lint, acceptance_bar, score_ui) and can keep design memory in a `.ui-craft/` folder. Much smaller user base than Impeccable. |
| Source | <https://github.com/educlopez/ui-craft> |

```text
/plugin marketplace add educlopez/ui-craft
/plugin install ui-craft
```

<sub>Evidence: [1](https://github.com/educlopez/ui-craft) · [2](https://claudepluginhub.com/plugins/educlopez-ui-craft)</sub>

### UI UX Pro Max

🟡 situational · plugin · community (nextlevelbuilder)

Searchable database of UI styles, palettes, font pairings and chart types; proposes a design system per product type.

| | |
| --- | --- |
| Use when | Choosing a design system from scratch; can sit next to Impeccable as a reference source. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Requires | Python 3 |
| Source | <https://github.com/nextlevelbuilder/ui-ux-pro-max-skill> |

```text
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

<sub>Evidence: [1](https://x-cmd.com/skill/nextlevelbuilder/ui-ux-pro-max-skill)</sub>

### Unslop (heydamir)

🟡 situational · plugin · community (Damir Sokolovsky) · ★ 34k (2026-12)

Audits an existing screen for AI-looking design signs, proposes a direction, then fixes spacing, colour, icons, copy, type, layout and motion in ordered passes.

| | |
| --- | --- |
| Use when | An existing screen looks AI-generated and needs a redesign, and no other design skill is in use. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | no |
| Requires | optional: Playwright and Chromium to copy a live page; FFmpeg for story videos |
| Conflicts with | impeccable, hallmark, taste-skill, unslop-anything, ui-craft |
| Notes | Shows its audit and direction and waits for an answer before editing. Generating a hero image uses a paid image service and is confirmed each time. A different project from unslop-anything. CC BY 4.0, so copies and adaptations need credit. |
| Source | <https://github.com/heydamir/unslop> |

```text
claude plugin install unslop --marketplace heydamir/unslop
```

<sub>Evidence: [1](https://github.com/heydamir/unslop) · [2](https://github.com/heydamir/unslop/blob/main/skills/unslop/SKILL.md)</sub>

### visual-explainer

🟡 situational · skill · community (Nico Bailon) · ★ 11.9k (2026-12)

Turns diffs, plans and data tables into one-page HTML explanations or slides.

| | |
| --- | --- |
| Use when | Reviewing large diffs or plans visually. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Notes | MIT. |
| Source | <https://github.com/nicobailon/visual-explainer> |

```text
/plugin marketplace add nicobailon/visual-explainer
/plugin install visual-explainer@visual-explainer-marketplace
```

<sub>Evidence: [1](https://github.com/nicobailon/visual-explainer)</sub>

### Open Design

🧺 cherry-pick · collection · community (nexu-io) · ★ 76k (2026-12)

Open-source alternative to Claude Design — desktop app plus 300+ skills and 142 design systems.

| | |
| --- | --- |
| Use when | You need one specific skill from it (e.g. apple-hig, threejs, swiftui-design). |
| Avoid when | Installing the whole set — hundreds of skills land in the project. |
| Context cost | **high** |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/nexu-io/open-design> |

```text
npx skills add nexu-io/open-design --skill <name> --agent claude-code
```

<sub>Evidence: [1](https://claudemarketplaces.com/skills/nexu-io/open-design) · [2](https://hermesatlas.com/projects/nexu-io/open-design)</sub>

### taste-skill

🔴 avoid · skill · community (Leonxlnx)

Anti-generic front-end rules for landing pages and portfolios.

| | |
| --- | --- |
| Avoid when | Same job as Impeccable or Hallmark with conflicting rules — install one design skill. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | impeccable, ui-craft, unslop |
| Source | <https://github.com/Leonxlnx/taste-skill> |

```text
npx skills add Leonxlnx/taste-skill
```

<sub>Evidence: [1](https://weihaoqu.github.io/learnAIDoc/wiki/taste-skill-ai-frontend-design/)</sub>

### unslop-anything

🔴 avoid · skill · community (erkamyaman)

Finds and fixes AI-looking UI and UX in web and mobile apps.

| | |
| --- | --- |
| Avoid when | Impeccable's audit and polish commands already cover this. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | impeccable, ui-craft, unslop |
| Source | <https://github.com/erkamyaman/unslop-anything> |

```text
git clone https://github.com/erkamyaman/unslop-anything
```

<sub>Evidence: [1](https://skillsllm.com/skill/unslop-anything)</sub>
