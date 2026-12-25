# AI and machine-learning engineering

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-25 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [claude-api](#claude-api) | 🔵 recommended | skill | low | none |
| [Gemini API skills](#gemini-api-skills) | 🔵 recommended | plugin | low | none |
| [Hugging Face skills](#hugging-face-skills) | 🔵 recommended | collection | low | none |
| [LangChain skills](#langchain-skills) | 🔵 recommended | plugin | medium | none |
| [LiveKit skills](#livekit-skills) | 🔵 recommended | plugin | low | none |
| [mcp-server-dev](#mcp-server-dev) | 🟡 situational | plugin | low | none |
| [Google skills](#google-skills) | 🧺 cherry-pick | collection | low | none |

### claude-api

🔵 recommended · skill · Anthropic (Anthropic)

Current reference for building with the Claude API and SDKs: models, tool use, streaming, caching and agents.

| | |
| --- | --- |
| Use when | The project calls the Claude API. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/skills/tree/main/skills/claude-api> |

```text
/plugin marketplace add anthropics/skills
/plugin install claude-api@anthropic-agent-skills
```

<sub>Evidence: [1](https://github.com/anthropics/skills/tree/main/skills/claude-api)</sub>

### Gemini API skills

🔵 recommended · plugin · official vendor (Google) · ★ 7.6k (2026-12)

Gemini API, Live API, embeddings and retrieval with current model names and SDKs.

| | |
| --- | --- |
| Use when | The project calls the Gemini API. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Gemini API key |
| Notes | Apache 2.0. |
| Source | <https://github.com/google-gemini/gemini-skills> |

```text
/plugin marketplace add google-gemini/gemini-skills
/plugin install gemini-skills@gemini-skills
```

<sub>Evidence: [1](https://github.com/google-gemini/gemini-skills)</sub>

### Hugging Face skills

🔵 recommended · collection · official vendor (Hugging Face) · ★ 11.5k (2026-12)

Hub CLI, datasets, model training, Gradio, jobs and SageMaker deployment.

| | |
| --- | --- |
| Use when | Training, evaluating or publishing models and datasets on the Hub. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Hugging Face token |
| Notes | Cloud jobs and training are billed. Apache 2.0. |
| Source | <https://github.com/huggingface/skills> |

```text
npx skills add huggingface/skills --skill hf-cli huggingface-datasets -a claude-code
```

<sub>Evidence: [1](https://github.com/huggingface/skills)</sub>

### LangChain skills

🔵 recommended · plugin · official vendor (LangChain) · ★ 1.4k (2026-12)

Building, tracing and evaluating agents with LangChain, LangGraph and Deep Agents.

| | |
| --- | --- |
| Use when | The project uses LangChain, LangGraph or LangSmith. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | Bundles MCP configuration. MIT. |
| Source | <https://github.com/langchain-ai/langchain-skills> |

```text
/plugin marketplace add langchain-ai/langchain-skills
/plugin install langchain-skills@langchain-skills
```

<sub>Evidence: [1](https://github.com/langchain-ai/langchain-skills)</sub>

### LiveKit skills

🔵 recommended · plugin · official vendor (LiveKit) · ★ 90 (2026-12)

Build, debug, simulate and evaluate real-time voice agents on LiveKit.

| | |
| --- | --- |
| Use when | The product is a real-time voice or video agent on LiveKit. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | MIT. |
| Source | <https://github.com/livekit/agent-skills> |

```text
/plugin marketplace add livekit/agent-skills
/plugin install livekit@livekit
```

<sub>Evidence: [1](https://github.com/livekit/agent-skills)</sub>

### mcp-server-dev

🟡 situational · plugin · Anthropic (Anthropic)

Skills for designing and building MCP servers: remote, bundled or local deployment, tool design, auth and interactive apps.

| | |
| --- | --- |
| Use when | The project is an MCP server or ships one. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev> |

```text
/plugin install mcp-server-dev@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev)</sub>

### Google skills

🧺 cherry-pick · collection · official vendor (Google) · ★ 26.5k (2026-12)

Google's skill catalogue: BigQuery, Cloud SQL, AlloyDB, Firestore, GKE, Genkit and the agent platform.

| | |
| --- | --- |
| Use when | The project uses a specific Google Cloud product. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Google Cloud project |
| Notes | More than 240 skills; install one plugin per product. Apache 2.0. |
| Source | <https://github.com/google/skills> |

```text
claude plugin marketplace add google/skills
claude plugin install bigquery@google-plugins
```

<sub>Evidence: [1](https://github.com/google/skills)</sub>
