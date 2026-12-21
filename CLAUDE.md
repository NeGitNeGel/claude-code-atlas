# CLAUDE.md

Notes for Claude (and humans) working on this repository.

## What this repo is

Claude Code Atlas: an evidence-based catalog of Claude Code plugins, skills and MCP servers, a decision framework, starter kits, and the `stack-atlas` plugin that applies them.

## Source of truth

- `catalog/catalog.yaml` — every tool. Schema in `docs/schema.md`.
- `catalog/kits.yaml` — starter kits; they may only reference tool ids that exist and are not `avoid`.
- Everything in `docs/catalog/`, `docs/starter-kits.md`, the README blocks between `<!-- atlas:... -->` markers and `plugins/stack-atlas/skills/*/references/` is **generated**. Never edit it by hand.

## After any change

```
pip install pyyaml
python3 scripts/validate.py   # must print "0 errors"
python3 scripts/build.py      # regenerate, then commit the result
```

CI runs the same two steps and fails if generated files are stale.

## Rules for catalog entries

- Every claim needs an `evidence` link. Prefer the tool's repo or vendor docs; independent tests beat marketing.
- `conflicts` must be listed on both tools.
- `stars` is always dated: `"12.3k (2026-12)"`.
- The plugin directory refuses plugin files that contain install steps, commands, web addresses or names of settings, credentials, hooks and agent files (rules in `scripts/policy.py`). The bundled copy therefore omits `install`, `source`, `evidence` and `stars`. Write `catalog.yaml` normally; if a field needs such a word, add plain wording for it in `catalog/plugin-wording.yaml`, keeping every warning. Without it the field is left out and listed in `left_out`. When you change a field that has plain wording, update both.
- Verdicts follow `docs/decision-framework.md`; explain anything unusual in `notes`.

## Workflow

- `main` is protected: work on a branch and open a pull request; squash merge only.
- Release tags `v*` are protected and releases are immutable. Bump `plugins/stack-atlas/.claude-plugin/plugin.json` only when the plugin itself changes, and add a `CHANGELOG.md` entry.
- Contributors come from forks. Review their diffs and CI results; do not run their code with secrets.
- Bilingual READMEs: `README.md` (English, canonical) and `README.tr.md` (Turkish). Keep them in step.
