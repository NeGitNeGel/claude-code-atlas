# Contributing

Thank you for helping keep the atlas accurate. The bar is simple: **every claim needs a source, and every verdict needs a reason.**

## Add or update a tool

1. Edit `catalog/catalog.yaml` only. Field rules are in [docs/schema.md](docs/schema.md).
2. Score the tool with the [decision framework](docs/decision-framework.md) and set `verdict` accordingly.
3. Add `evidence` URLs you actually opened. Prefer the repository, vendor docs and independent tests.
4. If it does the same job as an existing entry, add it to `conflicts` on **both** entries.
5. Run:

   ```bash
   pip install pyyaml
   python3 scripts/validate.py
   python3 scripts/build.py
   ```

6. Commit the YAML **and** the regenerated pages. CI fails if they are out of sync.

## Change a verdict

Open a pull request that cites new evidence — an independent test, a breaking change, an abandoned repo. Opinions alone do not move a verdict.

## Report something outdated

Use the **Outdated or broken entry** issue form. Include the link that shows the change.

## Style

- Plain words, short sentences, concrete facts (numbers, versions, dates).
- No marketing adjectives. "Fast" needs a number; "best" needs a comparison.
- Never undated star counts.

## What we will not add

- Tools whose main purpose breaks a licence, terms of service or the law.
- Pages that only re-host another project's skills without changes.
- Entries without a reachable source.

By taking part you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
