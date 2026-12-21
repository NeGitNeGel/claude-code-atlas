#!/usr/bin/env python3
"""Validate catalog/catalog.yaml and catalog/kits.yaml.

Usage:
  python3 scripts/validate.py              # schema and consistency checks
  python3 scripts/validate.py --links      # also check that every URL answers

Exit code 0 means the catalog is valid.
"""
from __future__ import annotations

import re
import sys
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

from policy import refused

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog" / "catalog.yaml"
KITS = ROOT / "catalog" / "kits.yaml"
WORDING = ROOT / "catalog" / "plugin-wording.yaml"

KINDS = {"plugin", "skill", "mcp", "cli", "template", "collection", "app", "library"}
MAINTAINERS = {"anthropic", "vendor", "community"}
COSTS = {"low", "medium", "high"}
IMPACTS = {"none", "own-folder", "project-config", "project-files"}
VERDICTS = {"core", "recommended", "situational", "cherry-pick", "avoid", "dependency"}
PAID = {True, False, "optional"}
REQUIRED = [
    "id", "name", "kind", "categories", "maintainer", "source", "summary",
    "install", "context_cost", "file_impact", "paid", "runs_on_user_machine",
    "verdict", "evidence",
]


class UniqueKeyLoader(yaml.SafeLoader):
    """SafeLoader that rejects duplicate keys, which YAML otherwise drops silently."""


def _unique_mapping(loader, node, deep=False):
    keys = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in keys:
            raise yaml.constructor.ConstructorError(
                None, None, f"duplicate key {key!r}", key_node.start_mark
            )
        keys.add(key)
    return yaml.SafeLoader.construct_mapping(loader, node, deep)


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping
)


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return yaml.load(fh, Loader=UniqueKeyLoader)


def check_catalog(data: dict) -> tuple[list[str], dict]:
    errors: list[str] = []
    categories = data.get("categories") or {}
    tools = data.get("tools") or []
    seen: dict[str, dict] = {}

    for i, tool in enumerate(tools):
        where = f"tools[{i}] ({tool.get('id', '?')})"
        for field in REQUIRED:
            if field not in tool:
                errors.append(f"{where}: missing field '{field}'")
        tid = tool.get("id")
        if tid in seen:
            errors.append(f"{where}: duplicate id '{tid}'")
        seen[tid] = tool
        if "stars" in tool:
            stars = tool["stars"]
            if not isinstance(stars, str) or not re.fullmatch(
                r"[0-9]+(?:(?:\.[0-9]+)?[kM])? \([0-9]{4}-(?:0[1-9]|1[0-2])\)", stars
            ):
                errors.append(f"{where}: invalid stars {stars!r}, expected a count followed by (YYYY-MM)")
        if tool.get("kind") not in KINDS:
            errors.append(f"{where}: kind '{tool.get('kind')}' not in {sorted(KINDS)}")
        if tool.get("maintainer") not in MAINTAINERS:
            errors.append(f"{where}: maintainer '{tool.get('maintainer')}' not in {sorted(MAINTAINERS)}")
        if tool.get("context_cost") not in COSTS:
            errors.append(f"{where}: context_cost '{tool.get('context_cost')}' not in {sorted(COSTS)}")
        if tool.get("file_impact") not in IMPACTS:
            errors.append(f"{where}: file_impact '{tool.get('file_impact')}' not in {sorted(IMPACTS)}")
        if tool.get("verdict") not in VERDICTS:
            errors.append(f"{where}: verdict '{tool.get('verdict')}' not in {sorted(VERDICTS)}")
        if tool.get("paid") not in PAID:
            errors.append(f"{where}: paid must be true, false or 'optional'")
        if not isinstance(tool.get("runs_on_user_machine"), bool):
            errors.append(f"{where}: runs_on_user_machine must be true or false")
        for cat in tool.get("categories") or []:
            if cat not in categories:
                errors.append(f"{where}: unknown category '{cat}'")
        if not tool.get("evidence"):
            errors.append(f"{where}: at least one evidence URL is required")
        if tool.get("verdict") == "avoid" and not (tool.get("avoid_when") or tool.get("notes")):
            errors.append(f"{where}: an 'avoid' verdict must say why (avoid_when or notes)")
        if tool.get("verdict") in {"core", "recommended", "situational"} and not tool.get("use_when"):
            errors.append(f"{where}: verdict '{tool.get('verdict')}' needs use_when")
        for field in ("install", "requires", "evidence", "conflicts", "categories"):
            for item in tool.get(field) or []:
                if not isinstance(item, str):
                    errors.append(f"{where}: {field} item is not a string (quote it): {item!r}")
        for field in ("summary", "use_when", "avoid_when", "notes", "name"):
            if field in tool and not isinstance(tool[field], str):
                errors.append(f"{where}: {field} must be a string")
        summary = tool.get("summary") or ""
        if len(summary) > 220:
            errors.append(f"{where}: summary is {len(summary)} chars; keep it under 220")

    for tid, tool in seen.items():
        for other in tool.get("conflicts") or []:
            if other not in seen:
                errors.append(f"{tid}: conflicts with unknown id '{other}'")
            elif tid not in (seen[other].get("conflicts") or []):
                errors.append(f"{tid}: conflicts with '{other}' but '{other}' does not list '{tid}' back")
    return errors, seen


def check_kits(kits: dict, tools: dict) -> list[str]:
    errors: list[str] = []
    ids = set()
    for kit in kits.get("kits") or []:
        kid = kit.get("id")
        if kid in ids:
            errors.append(f"kit '{kid}': duplicate id")
        ids.add(kid)
        refs = list(kit.get("install") or []) + list(kit.get("skip") or [])
        for cond in kit.get("add_if") or []:
            refs += cond.get("add") or []
        for ref in refs:
            if ref not in tools:
                errors.append(f"kit '{kid}': unknown tool id '{ref}'")
        for ref in kit.get("install") or []:
            if ref in tools and tools[ref]["verdict"] == "avoid":
                errors.append(f"kit '{kid}': installs '{ref}', which is marked avoid")
        installed = set(kit.get("install") or [])
        for ref in installed:
            for other in (tools.get(ref) or {}).get("conflicts") or []:
                if other in installed:
                    errors.append(f"kit '{kid}': installs conflicting tools '{ref}' and '{other}'")
    return errors


def check_plugin_policy(tools: dict) -> list[str]:
    """Every text file in the plugin must avoid the wording the directory refuses."""
    errors = [f"plugin-wording.yaml: unknown tool '{tid}'" for tid in load(WORDING) if tid not in tools]
    for tid, fields in load(WORDING).items():
        errors += [f"plugin-wording.yaml: '{tid}' rewords '{f}', which the catalog entry does not have"
                   for f in fields if f not in tools.get(tid, {f: 1})]
    for path in sorted((ROOT / "plugins").rglob("*")):
        if path.suffix not in (".md", ".yaml") or path.name == "README.md":
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            errors += [f"{path.relative_to(ROOT)}:{number}: {why} ('{m}'), which the plugin directory refuses"
                       for m, why in refused(line)]
    # Links are allowed in the plugin's README and in the link fields of plugin.json.
    for readme in (ROOT / "plugins").glob("*/README.md"):
        errors += [f"{readme.relative_to(ROOT)}: {why} ('{m}'), which the plugin directory refuses"
                   for m, why in refused(readme.read_text(encoding="utf-8")) if why != "a web address"]
    return errors


def check_url(url: str) -> str | None:
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "claude-code-atlas-linkcheck"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            if resp.status >= 400:
                return f"{url} -> HTTP {resp.status}"
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403, 429):  # reachable but gated or rate-limited
            return None
        return f"{url} -> HTTP {exc.code}"
    except Exception as exc:  # noqa: BLE001
        return f"{url} -> {type(exc).__name__}"
    return None


def check_links(tools: dict) -> list[str]:
    urls = set()
    for tool in tools.values():
        urls.add(tool["source"])
        urls.update(tool.get("evidence") or [])
    urls = {u for u in urls if u.startswith("http")}
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = pool.map(check_url, sorted(urls))
    return [r for r in results if r]


def main() -> int:
    data = load(CATALOG)
    errors, tools = check_catalog(data)
    errors += check_kits(load(KITS), tools)
    errors += check_plugin_policy(tools)
    if "--links" in sys.argv:
        broken = check_links(tools)
        for b in broken:
            print(f"warning: broken link {b}")
    for e in errors:
        print(f"error: {e}")
    print(f"{len(tools)} tools, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
