---
name: audit
description: Review the plugins, skills and MCP servers a project uses and recommend what to keep, replace or remove. Use when the session feels slow or expensive, when the context fills quickly, after a project changes direction, or when the user asks to clean up or audit their Claude Code setup.
---

# Atlas audit

Find add-ons that cost more than they give, and conflicting tools doing the same job.

Bundled data: `references/catalog.yaml` (verdicts, context cost, conflicts) and `references/kits.yaml`. The catalog is large, so do not read it whole: search it for the category (for example `- cloud`), the vendor or the id you need, and read only the matching entries.

An entry with `left_out` has more details on its Atlas page (the NeGitNeGel/claude-code-atlas project on GitHub, one page per category). Say so when a decision depends on them.

## Steps

1. **Inventory.** List what is active for this project: the skills, plugins and MCP servers you can see in this session, and what `ATLAS.md` records if it exists. Ask the user what else is in use, including anything that runs automatically. Do not open files that can hold private values.
2. **Match** each item to a catalog entry by name. Mark unknown items as *unreviewed*.
3. **Flag**, for each item:
   - verdict `avoid` in the catalog → recommend removal, quoting `avoid_when`;
   - two items listed in each other's `conflicts` → keep one, say which and why;
   - `context_cost: high` with no clear use in this project → recommend removal;
   - not related to the project's current stack or goals → recommend removal;
   - something that runs automatically on every step → name it and what it does;
   - a whole `cherry-pick` collection in use → recommend keeping only the skills that are needed;
   - unreviewed items → score them with the six criteria in the bootstrap skill.
4. **Check for gaps:** compare against the closest kit in `references/kits.yaml` and note any missing tool that would do a core job.
5. **Report** one table: item · keep / replace / remove · reason. Put removals first. Then list gaps.
6. **Leave the changes to the user.** They remove or replace what they approve. For a replacement, name the tool, its maker and its Atlas category page. Then update `ATLAS.md`.

Never recommend removing something the user added for a reason recorded in `ATLAS.md` without pointing to that reason first.
