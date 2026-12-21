# Science and academic research

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-22 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Academic Research Skills](#academic-research-skills) | 🟡 situational | plugin | medium | own folder |
| [Google DeepMind science skills](#google-deepmind-science-skills) | 🧺 cherry-pick | collection | low | none |
| [Scientific Agent Skills (K-Dense)](#scientific-agent-skills-k-dense) | 🧺 cherry-pick | collection | medium | none |

### Academic Research Skills

🟡 situational · plugin · community (Cheng-I Wu) · ★ 61.4k (2026-12)

Research, drafting, peer-review simulation and revision pipeline for academic papers.

| | |
| --- | --- |
| Use when | Writing or reviewing an academic paper. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Notes | CC BY-NC 4.0: non-commercial use only. Installs hooks. Check your institution's and journal's AI policy. |
| Source | <https://github.com/Imbad0202/academic-research-skills> |

```text
/plugin marketplace add Imbad0202/academic-research-skills
/plugin install academic-research-skills
```

<sub>Evidence: [1](https://github.com/Imbad0202/academic-research-skills)</sub>

### Google DeepMind science skills

🧺 cherry-pick · collection · official vendor (Google DeepMind) · ★ 3.9k (2026-12)

40 skills that query scientific databases such as AlphaFold, ChEMBL, ClinVar, Ensembl and gnomAD.

| | |
| --- | --- |
| Use when | Genomics, protein or drug-discovery work that needs database lookups. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Apache 2.0. |
| Source | <https://github.com/google-deepmind/science-skills> |

```text
npx skills add google-deepmind/science-skills --skill alphafold_database_fetch_and_analyze -a claude-code
```

<sub>Evidence: [1](https://github.com/google-deepmind/science-skills)</sub>

### Scientific Agent Skills (K-Dense)

🧺 cherry-pick · collection · community (K-Dense) · ★ 61.2k (2026-12)

177 skills for biology, chemistry, medicine, physics and data analysis, covering common scientific libraries and databases.

| | |
| --- | --- |
| Use when | Scientific computing with a named library or database. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Take the skill for your library, not the set. Clinical skills are not a substitute for professional review. MIT. |
| Source | <https://github.com/K-Dense-AI/scientific-agent-skills> |

```text
npx skills add K-Dense-AI/scientific-agent-skills --skill scanpy biopython -a claude-code
```

<sub>Evidence: [1](https://github.com/K-Dense-AI/scientific-agent-skills)</sub>
