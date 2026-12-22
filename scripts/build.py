#!/usr/bin/env python3
"""Generate the human-readable pages from catalog/catalog.yaml and catalog/kits.yaml.

Writes:
  docs/catalog/<category>.md       one page per category
  docs/starter-kits.md             all starter kits
  README.md                        the blocks between <!-- atlas:... --> markers
  plugins/stack-atlas/skills/*/references/*.yaml   plain-worded copy bundled with the plugin

Run after every catalog change:  python3 scripts/build.py
CI fails if the committed pages differ from what this script generates.
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

from policy import refused

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog" / "catalog.yaml"
KITS = ROOT / "catalog" / "kits.yaml"
WORDING = ROOT / "catalog" / "plugin-wording.yaml"
DOCS = ROOT / "docs"
CAT_DIR = DOCS / "catalog"

VERDICT_ORDER = ["core", "recommended", "situational", "cherry-pick", "dependency", "avoid"]
VERDICT_BADGE = {
    "core": "🟢 core",
    "recommended": "🔵 recommended",
    "situational": "🟡 situational",
    "cherry-pick": "🧺 cherry-pick",
    "dependency": "📦 dependency",
    "avoid": "🔴 avoid",
}
COST_LABEL = {"low": "low", "medium": "medium", "high": "**high**"}
IMPACT_LABEL = {
    "none": "none",
    "own-folder": "own folder",
    "project-config": "**settings / hooks / CLAUDE.md**",
    "project-files": "**project files**",
}
MAINT_LABEL = {"anthropic": "Anthropic", "vendor": "official vendor", "community": "community"}


def load(path: Path):
    with path.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def esc(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def paid_label(value) -> str:
    return {True: "yes", False: "no", "optional": "optional"}[value]


def tool_block(t: dict) -> str:
    lines = [f"### {t['name']}", ""]
    meta = [
        VERDICT_BADGE[t["verdict"]],
        t["kind"],
        MAINT_LABEL[t["maintainer"]] + (f" ({t['author']})" if t.get("author") else ""),
    ]
    if t.get("stars"):
        meta.append(f"★ {t['stars']}")
    lines.append(" · ".join(meta))
    lines.append("")
    lines.append(t["summary"])
    lines.append("")
    lines.append("| | |")
    lines.append("| --- | --- |")
    if t.get("use_when"):
        lines.append(f"| Use when | {esc(t['use_when'])} |")
    if t.get("avoid_when"):
        lines.append(f"| Avoid when | {esc(t['avoid_when'])} |")
    lines.append(f"| Context cost | {COST_LABEL[t['context_cost']]} |")
    lines.append(f"| Writes to | {IMPACT_LABEL[t['file_impact']]} |")
    lines.append(f"| Paid | {paid_label(t['paid'])} |")
    lines.append(f"| Needs your own machine | {'yes' if t['runs_on_user_machine'] else 'no'} |")
    if t.get("requires"):
        lines.append(f"| Requires | {esc(', '.join(t['requires']))} |")
    if t.get("conflicts"):
        lines.append(f"| Conflicts with | {', '.join(t['conflicts'])} |")
    if t.get("notes"):
        lines.append(f"| Notes | {esc(t['notes'])} |")
    lines.append(f"| Source | <{t['source']}> |")
    lines.append("")
    if t.get("install"):
        lines.append("```text")
        lines.extend(t["install"])
        lines.append("```")
        lines.append("")
    ev = " · ".join(f"[{i + 1}]({u})" for i, u in enumerate(t["evidence"]))
    lines.append(f"<sub>Evidence: {ev}</sub>")
    lines.append("")
    return "\n".join(lines)


def category_page(cat_id: str, title: str, tools: list[dict], last_reviewed: str) -> str:
    tools = sorted(tools, key=lambda t: (VERDICT_ORDER.index(t["verdict"]), t["name"].lower()))
    out = [
        f"# {title}",
        "",
        f"<sub>Generated from `catalog/catalog.yaml` · last reviewed {last_reviewed} · "
        "[how verdicts are decided](../decision-framework.md)</sub>",
        "",
        "| Tool | Verdict | Kind | Context cost | Writes to |",
        "| --- | --- | --- | --- | --- |",
    ]
    for t in tools:
        anchor = re.sub(r"[^a-z0-9 -]", "", t["name"].lower()).replace(" ", "-")
        out.append(
            f"| [{esc(t['name'])}](#{anchor}) | {VERDICT_BADGE[t['verdict']]} | {t['kind']} | "
            f"{t['context_cost']} | {IMPACT_LABEL[t['file_impact']].replace('**', '')} |"
        )
    out.append("")
    for t in tools:
        out.append(tool_block(t))
    return "\n".join(out)


def kits_page(kits: list[dict], tools: dict) -> str:
    out = [
        "# Starter kits",
        "",
        "<sub>Generated from `catalog/kits.yaml`. The smallest set that covers each project type — "
        "add more only when the project needs it.</sub>",
        "",
    ]
    for k in kits:
        out += [f"## {k['name']}", "", k["for"], "", "**Install:**", ""]
        for ref in k["install"]:
            t = tools[ref]
            out.append(f"- **{t['name']}** — {t['summary']}")
        if k.get("add_if"):
            out += ["", "**Add only if:**", ""]
            for cond in k["add_if"]:
                names = ", ".join(tools[r]["name"] for r in cond["add"])
                out.append(f"- {cond['when']} → {names}")
        if k.get("skip"):
            out += ["", "**Skip:** " + ", ".join(tools[r]["name"] for r in k["skip"])]
        out += ["", "<details><summary>Copy-paste install commands</summary>", "", "```text"]
        for ref in k["install"]:
            for cmd in tools[ref].get("install") or []:
                out.append(cmd)
        out += ["```", "", "</details>", ""]
    return "\n".join(out)


def readme_category_table(categories: dict, by_cat: dict) -> str:
    rows = ["| Category | Tools | Start with |", "| --- | --- | --- |"]
    for cat_id, title in categories.items():
        tools = by_cat.get(cat_id, [])
        if not tools:
            continue
        top = [t for t in tools if t["verdict"] in ("core", "recommended")]
        top = sorted(top, key=lambda t: VERDICT_ORDER.index(t["verdict"]))[:3]
        start = ", ".join(t["name"] for t in top) or "—"
        rows.append(f"| [{title}](docs/catalog/{cat_id}.md) | {len(tools)} | {start} |")
    return "\n".join(rows)


def readme_kits_table(kits: list[dict]) -> str:
    rows = ["| Kit | For |", "| --- | --- |"]
    for k in kits:
        anchor = re.sub(r"[^a-z0-9 -]", "", k["name"].lower()).replace(" ", "-")
        rows.append(f"| [{k['name']}](docs/starter-kits.md#{anchor}) | {k['for']} |")
    return "\n".join(rows)


def readme_avoid_table(tools: list[dict]) -> str:
    rows = ["| Tool | Why not |", "| --- | --- |"]
    for t in sorted((t for t in tools if t["verdict"] == "avoid"), key=lambda t: t["name"].lower()):
        rows.append(f"| {esc(t['name'])} | {esc(t.get('avoid_when') or t.get('notes'))} |")
    return "\n".join(rows)


def replace_block(text: str, name: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- atlas:{name} -->)(.*?)(<!-- /stack-atlas:{name} -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"README.md is missing the <!-- atlas:{name} --> block")
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(3)}", text)


# Category ids and titles reworded for the bundled copy: id -> (bundled id, bundled title).
BUNDLED_CATEGORY = {"token-efficiency": ("context-efficiency", "Context efficiency and output style")}


def bundled_tool(tool: dict, wording: dict) -> dict:
    """One catalog entry in wording the plugin directory accepts (see policy.py)."""
    plain = wording.get(tool["id"], {})
    out: dict = {}
    left_out = []
    for field, value in tool.items():
        if field in ("install", "source", "evidence", "stars"):
            continue  # on the Atlas page; web addresses would also block later plugin updates
        value = plain.get(field, value)
        if field == "categories":
            value = [BUNDLED_CATEGORY.get(c, (c,))[0] for c in value]
        if field == "conflicts":
            value = [wording.get(c, {}).get("id", c) for c in value]
        if refused(" ; ".join(value) if isinstance(value, list) else str(value)):
            left_out.append(field)
        else:
            out[field] = value
    missing = {"id", "name", "summary", "verdict", "categories"} - out.keys()
    if missing:
        raise SystemExit(f"{tool['id']}: add plain wording for {sorted(missing)} in catalog/plugin-wording.yaml")
    if left_out:
        out["left_out"] = left_out
    return out


def bundled_kit(kit: dict, wording: dict) -> dict:
    def ids(refs):
        return [wording.get(r, {}).get("id", r) for r in refs]

    out = {k: kit[k] for k in ("id", "name", "for")}
    out["for"] = out["for"].replace(".js", "")
    out["start_with"] = ids(kit["install"])
    if kit.get("add_if"):
        out["add_if"] = [{"when": c["when"].replace(".js", ""), "add": ids(c["add"])} for c in kit["add_if"]]
    if kit.get("skip"):
        out["skip"] = ids(kit["skip"])
    return out


def write_bundled(data: dict, kits: list[dict]) -> None:
    wording = load(WORDING)
    header = "# Generated from the Claude Code Atlas catalog. Do not edit.\n"
    files = {
        "catalog.yaml": (
            header + "# left_out lists details that are only on the tool's Atlas page.\n",
            {
                "meta": data["meta"],
                "categories": dict(BUNDLED_CATEGORY.get(c, (c, title)) for c, title in data["categories"].items()),
                "tools": [bundled_tool(t, wording) for t in data["tools"]],
            },
        ),
        "kits.yaml": (header, {"kits": [bundled_kit(k, wording) for k in kits]}),
    }
    for skill_dir in (ROOT / "plugins" / "stack-atlas" / "skills").glob("*"):
        ref = skill_dir / "references"
        if ref.is_dir():
            for name, (head, body) in files.items():
                text = yaml.safe_dump(body, sort_keys=False, allow_unicode=True, width=120)
                (ref / name).write_text(head + text, encoding="utf-8")


def main() -> None:
    data = load(CATALOG)
    kits = load(KITS)["kits"]
    categories = data["categories"]
    tools = data["tools"]
    by_id = {t["id"]: t for t in tools}
    by_cat: dict[str, list[dict]] = {}
    for t in tools:
        for c in t["categories"]:
            by_cat.setdefault(c, []).append(t)

    CAT_DIR.mkdir(parents=True, exist_ok=True)
    for old in CAT_DIR.glob("*.md"):
        old.unlink()
    for cat_id, title in categories.items():
        if by_cat.get(cat_id):
            page = category_page(cat_id, title, by_cat[cat_id], data["meta"]["last_reviewed"])
            (CAT_DIR / f"{cat_id}.md").write_text(page, encoding="utf-8")

    (DOCS / "starter-kits.md").write_text(kits_page(kits, by_id), encoding="utf-8")

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = replace_block(readme, "categories", readme_category_table(categories, by_cat))
    readme = replace_block(readme, "kits", readme_kits_table(kits))
    readme = replace_block(readme, "avoid", readme_avoid_table(tools))
    readme = replace_block(readme, "count", f"**{len(tools)} tools** · last reviewed **{data['meta']['last_reviewed']}**")
    readme_path.write_text(readme, encoding="utf-8")

    write_bundled(data, kits)

    print(f"built {len(by_cat)} category pages, {len(kits)} kits")


if __name__ == "__main__":
    main()
