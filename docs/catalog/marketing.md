# Marketing, SEO and social

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-24 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Marketing (Anthropic)](#marketing-anthropic) | 🔵 recommended | plugin | medium | none |
| [ASO skills](#aso-skills) | 🟡 situational | plugin | low | none |
| [Claude Ads](#claude-ads) | 🟡 situational | plugin | medium | none |
| [Claude SEO](#claude-seo) | 🟡 situational | plugin | medium | own folder |
| [Hyper Marketing](#hyper-marketing) | 🟡 situational | plugin | medium | none |
| [Windsor.ai](#windsorai) | 🟡 situational | plugin | medium | none |
| [marketingskills (Corey Haines)](#marketingskills-corey-haines) | 🧺 cherry-pick | collection | low | settings / hooks / CLAUDE.md |

### Marketing (Anthropic)

🔵 recommended · plugin · Anthropic (Anthropic)

Brand-voice review, campaign plans, competitive briefs, content, email sequences, SEO audit; connectors for Ahrefs, Canva, HubSpot, Klaviyo and more.

| | |
| --- | --- |
| Use when | Content and campaign work. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/knowledge-work-plugins> |

```text
/plugin install marketing@knowledge-work-plugins
```

<sub>Evidence: [1](https://github.com/anthropics/knowledge-work-plugins)</sub>

### ASO skills

🟡 situational · plugin · community (Appeeky) · ★ 2.4k (2026-12)

40 App Store and Google Play skills: listing audits, keywords, icons, Apple Search Ads and rejection recovery.

| | |
| --- | --- |
| Use when | Publishing or growing a mobile app. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | From the maker of the Appeeky data service. MIT. |
| Source | <https://github.com/appeeky/aso-skills> |

```text
npx skills add appeeky/aso-skills --skill aso-audit -a claude-code
```

<sub>Evidence: [1](https://github.com/appeeky/aso-skills)</sub>

### Claude Ads

🟡 situational · plugin · community (AgriciDaniel) · ★ 11.9k (2026-12)

Audits and plans paid campaigns across Google, Meta, YouTube, LinkedIn, Microsoft, Amazon and other platforms.

| | |
| --- | --- |
| Use when | You run paid ads on more than one platform. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | Confirm any change to budgets or live campaigns yourself. MIT. |
| Source | <https://github.com/AgriciDaniel/claude-ads> |

```text
/plugin install paid-ads --marketplace agricidaniel/claude-ads
```

<sub>Evidence: [1](https://github.com/AgriciDaniel/claude-ads)</sub>

### Claude SEO

🟡 situational · plugin · community (AgriciDaniel) · ★ 36.5k (2026-12)

SEO suite: technical audits, content quality, schema, local SEO, hreflang and AI-search visibility.

| | |
| --- | --- |
| Use when | SEO is a main workstream, not a one-off check. |
| Context cost | medium |
| Writes to | own folder |
| Paid | optional |
| Needs your own machine | no |
| Requires | Python 3.11+, Node.js |
| Notes | Installs guard hooks. Without Google API keys its Core Web Vitals are lab estimates; DataForSEO features are billed. For one task, take seo-audit from marketingskills. MIT. |
| Source | <https://github.com/AgriciDaniel/claude-seo> |

```text
/plugin marketplace add AgriciDaniel/claude-seo
/plugin install claude-seo@agricidaniel-claude-seo
```

<sub>Evidence: [1](https://github.com/AgriciDaniel/claude-seo)</sub>

### Hyper Marketing

🟡 situational · plugin · official vendor (Hyper AI)

30 skills over 100+ integrations — ads on six networks, organic social, SEO and AI-search research, ad creative.

| | |
| --- | --- |
| Use when | Running ads and social end to end from Claude. |
| Context cost | medium |
| Writes to | none |
| Paid | yes |
| Needs your own machine | no |
| Conflicts with | windsor-ai |
| Source | <https://claude.com/plugins> |

```text
# Anthropic Directory: /plugin → Discover → Hyper Marketing
```

<sub>Evidence: [1](https://claude.com/plugins)</sub>

### Windsor.ai

🟡 situational · plugin · official vendor (Windsor.ai)

Google, Meta, TikTok, LinkedIn and Microsoft ads plus GA4, Search Console, Shopify, Stripe and 350+ sources; reports and budget/bid changes.

| | |
| --- | --- |
| Use when | Running and reporting paid ads. |
| Context cost | medium |
| Writes to | none |
| Paid | yes |
| Needs your own machine | no |
| Conflicts with | hyper-marketing |
| Source | <https://github.com/windsor-ai/claude-windsor-ai-plugin> |

```text
# Anthropic Directory: /plugin → Discover → Windsor.ai
```

<sub>Evidence: [1](https://claude.com/plugins)</sub>

### marketingskills (Corey Haines)

🧺 cherry-pick · collection · community (Corey Haines) · ★ 64.0k (2026-12)

53 marketing skills — copywriting, marketing-psychology, schema (JSON-LD), CRO, SEO audits, pricing, cold email, ads and more — each with references and evals.

| | |
| --- | --- |
| Use when | Landing pages, pricing pages and launches that need conversion copy, honest persuasion and structured data. |
| Context cost | low |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Notes | Strong picks are `copywriting` (diagnoses the brief, keeps claims supportable), `marketing-psychology` (biases and persuasion, with an honesty check) and `schema` (JSON-LD and rich-result eligibility). The skills cross-reference each other, so a few extra may be suggested. Overlaps with Anthropic's Marketing plugin; keep one as the default. The skills CLI writes into the project's skills folder. MIT. |
| Source | <https://github.com/coreyhaines31/marketingskills> |

```text
# pick only what you need:
npx skills add coreyhaines31/marketingskills --skill copywriting marketing-psychology schema -a claude-code
# or everything: /plugin marketplace add coreyhaines31/marketingskills && /plugin install marketing-skills
```

<sub>Evidence: [1](https://github.com/coreyhaines31/marketingskills) · [2](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/SKILL.md)</sub>
