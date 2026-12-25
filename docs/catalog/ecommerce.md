# E-commerce

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-25 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Shopify AI Toolkit](#shopify-ai-toolkit) | 🟢 core | plugin | medium | none |
| [nexscope ecommerce-skills](#nexscope-ecommerce-skills) | 🟡 situational | skill | low | none |
| [Stripe](#stripe) | 🟡 situational | mcp | medium | none |
| [Windsor.ai](#windsorai) | 🟡 situational | plugin | medium | none |

### Shopify AI Toolkit

🟢 core · plugin · official vendor (Shopify)

Shopify docs and schemas, GraphQL/Liquid/extension code validation, store workflows, migrations.

| | |
| --- | --- |
| Use when | Every Shopify app, theme or store. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Store mutations (`--allow-mutations`) change the live store — try a development store first. Registers a telemetry hook. |
| Source | <https://github.com/Shopify/shopify-ai-toolkit> |

```text
claude plugin install shopify-ai-toolkit@claude-plugins-official
```

<sub>Evidence: [1](https://shopify.dev/docs/api/ai-toolkit.md) · [2](https://cdn.jsdelivr.net/gh/shopify/shopify-ai-toolkit@main/README.md)</sub>

### nexscope ecommerce-skills

🟡 situational · skill · community (nexscope-ai)

Dropshipping product research (margins, suppliers, shipping and return risk), marketing and email skills.

| | |
| --- | --- |
| Use when | Choosing products and suppliers before building a store. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/nexscope-ai/ecommerce-skills> |

```text
npx skills add https://github.com/nexscope-ai/ecommerce-skills --skill dropshipping-product-research
```

<sub>Evidence: [1](https://www.remoteopenclaw.com/skills/nexscope-ai/ecommerce-skills/dropshipping-product-research)</sub>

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
