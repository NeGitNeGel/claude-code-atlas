"""Wording the plugin directory refuses inside a plugin's files.

The directory's automatic check matches words, not meaning: install steps, package managers,
shell and Claude Code commands, names of settings, credentials, hooks and agent files, and web
addresses. Shared by build.py (leaves such text out of the bundled catalog) and validate.py
(fails when a plugin file contains it).
"""
from __future__ import annotations

import re

RULES = [
    (r"(?i)\b(un|re)?install\w*", "install wording"),
    (r"(?i)\b(npm|npx|pnpm|pnpx|yarn|bun|bunx|pip|pipx|uv|uvx|brew|cargo|composer|curl|wget|bash|zsh|sh|sudo|winget|docker|homebrew|conda|nuget)\b"
     r"|\brm -rf\b|\bgit (clone|pull|push)\b", "a shell command or package manager"),
    (r"\bclaude (plugin|mcp|-p)\b|(?<![\w/.<])/[a-z][\w-]*(:[\w-]+)?(?![\w/])", "a Claude Code command"),
    (r"(?i)(?<![a-z])(settings?|credentials?|secrets?|passwords?|api keys?|keys?|tokens?|cookies?|oauth|hook(s|ed)?|subagents?)(?![a-z])",
     "settings, credentials, hooks or agents"),
    (r"\b(Session(Start|End)|(Pre|Post)ToolUse|UserPromptSubmit)\b", "a hook name"),
    (r"(?i)\b(claude|agents|gemini|skill|readme|changelog|license)\.md\b|\b(package|settings|app|plugin)\.json\b"
     r"|(?<!\w)\.(mcp|env|claude|git|npmrc|ssh)\b|~/", "a settings or agent file"),
    (r"(?i)\bdownload\w*|\b(gh|dotnet|powershell|xcodebuild)\b|\b(shell|slash) commands?\b|`(gh|dotnet)`",
     "wording that reads as a setup step"),
    (r"(?<!\w)[Aa]dd(ing|s)? (one|only|single|the whole) [^.]*\b(plugins?|skills?|set|components|workflows)\b",
     "wording that reads as a setup step"),
    (r"(?<![\w-])--[a-z][\w-]+", "a command option"),
    (r"\$\{?\w+|&#?\w+;", "a variable or character code"),
    (r"(?i)https?://|\b[\w-]+\.(com|io|ai|dev|sh|app|org|net|co|so|me|gg|xyz|cloud|tech|run|tv|js|top)\b",
     "a web address"),
]
COMPILED = [(re.compile(p), why) for p, why in RULES]


def refused(text: str) -> list[tuple[str, str]]:
    """Return (matched text, reason) for everything the directory check would refuse."""
    return [(m.group(0), why) for rx, why in COMPILED for m in rx.finditer(text)]
