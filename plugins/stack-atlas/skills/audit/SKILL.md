---
name: audit
description: Review the plugins, skills, MCP servers and hooks installed for a project and recommend what to keep, replace or remove. Use when the session feels slow or expensive, when the context fills quickly, after a project changes direction, or when the user asks to clean up or audit their Claude Code setup.
---

# Atlas audit

Find add-ons that cost more than they give, and conflicting tools doing the same job.

Bundled data: `references/catalog.yaml` (verdicts, context cost, conflicts, measured results) and `references/kits.yaml`. The catalog is large, so do not read it whole: search it for the category (for example `- cloud`), the vendor or the id you need, and read only the matching entries.

## Steps

1. **Inventory.** Collect what is active for this project: `claude plugin list`, `claude mcp list`, `.claude/skills/`, `~/.claude/skills/`, `.mcp.json`, hooks in `.claude/settings.json` and `~/.claude/settings.json`, and `ATLAS.md` if it exists.
2. **Match** each item to a catalog entry by name or source. Mark unknown items as *unreviewed*.
3. **Flag**, for each item:
   - verdict `avoid` in the catalog → recommend removal, quoting `avoid_when`;
   - two items listed in each other's `conflicts` → keep one, say which and why;
   - `context_cost: high` with no clear use in this project → recommend removal;
   - not related to the project's current stack or goals → recommend removal;
   - a hook that runs on every tool call → name it and what it does;
   - a whole `cherry-pick` collection installed → recommend keeping only the skills in use;
   - unreviewed items → score them with the six criteria in the bootstrap skill.
4. **Check for gaps:** compare against the closest kit in `kits.yaml` and note any missing tool that would do a core job.
5. **Report** one table: item · keep / replace / remove · reason. Put removals first. Then list gaps.
6. **Act only on approval.** Remove or replace what the user approves, then update `ATLAS.md`.

Never remove something the user installed for a reason recorded in `ATLAS.md` without pointing to that reason first.
