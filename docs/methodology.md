# Methodology

How entries get into the atlas, and how much to trust them.

## Sources, in order of weight

1. **The tool's own repository and the vendor's documentation** — for what it is, how to install it and what it requires.
2. **Independent tests** — for whether it does what it claims. The JetBrains measurements of RTK and Ponytail are examples; where one exists, it overrides the README's own benchmark.
3. **Curated directories** (Anthropic's marketplace, skills.sh, claudemarketplaces.com, tessl, mcpservers.org) — for discovery, install counts and security scans.
4. **Articles and community lists** — for discovery only. Nothing enters the catalog on the strength of an article alone.

Every entry links the pages it rests on in `evidence`.

## What the fields mean, honestly

- **Star counts** are read from the repository page and dated by month. Stars measure attention, not quality; several popular tools here are marked `avoid`.
- **Context cost** is classified by mechanism, not measured. A `high` tool can still be worth it; the label tells you what you are paying.
- **Verdicts** are defaults for a typical project. The [decision framework](decision-framework.md) is what you apply to *your* project.
- **Unverified names** are listed at the end of the catalog so nobody re-searches them blindly. They are not recommendations.

## Review cycle

- `last_reviewed` in the catalog is the date of the last full pass.
- CI checks every link weekly and opens an issue for any that break.
- A pull request that changes a verdict must cite new evidence.

## What the atlas is not

- Not affiliated with Anthropic or any vendor listed.
- Not a security audit. Read what you install.
- Not exhaustive. It covers what a project needs, not everything that exists — that is what [the collections](catalog/collections.md) and directories are for.
