"""Deterministic README catalog renderer."""
from __future__ import annotations

from pathlib import Path
from typing import Any

BEGIN = "<!-- BEGIN AUTO-GENERATED CATALOG -->"
END = "<!-- END AUTO-GENERATED CATALOG -->"
CATEGORY_TITLES = {
    "official": "Official resources",
    "nse": "Nmap Scripting Engine (NSE)",
    "tools": "Tools",
    "libraries": "Libraries and parsers",
    "automation": "Automation and workflows",
    "reporting": "Reporting and visualization",
    "integrations": "Integrations",
    "datasets": "Datasets and fingerprints",
    "learning": "Learning resources",
}


def render_catalog(entries: list[dict[str, Any]]) -> str:
    sections: list[str] = []
    categories = sorted(
        {e.get("category", "other") for e in entries},
        key=lambda category: CATEGORY_TITLES.get(category, category).casefold(),
    )
    for category in categories:
        title = CATEGORY_TITLES.get(category, category.title())
        sections.append(f"### {title}\n")
        items = sorted(
            (entry for entry in entries if entry.get("category") == category),
            key=lambda entry: entry.get("name", "").casefold(),
        )
        for item in items:
            description = item.get("description", "").strip()
            verification = item.get("verification", {}).get("status", "pending")
            risk = item.get("risk", {}).get("level", "unknown")
            suffixes = [f"`{verification}`", f"risk: `{risk}`"]
            sections.append(
                f"- [{item.get('name', 'Unnamed')}]({item.get('url', '')}) — "
                f"{description} ({'; '.join(suffixes)})."
            )
        sections.append("")
    sections.append(
        "<sub>Verification and risk labels describe this catalog's review metadata; "
        "they are not a safety guarantee or endorsement.</sub>"
    )
    return "\n".join(sections).rstrip() + "\n"


def update_readme(readme_path: Path, generated: str, check: bool = False) -> bool:
    original = readme_path.read_text(encoding="utf-8")
    begin_count, end_count = original.count(BEGIN), original.count(END)
    if begin_count != 1 or end_count != 1:
        raise ValueError(f"README must contain exactly one {BEGIN!r} and one {END!r} marker")
    before, rest = original.split(BEGIN, 1)
    _, after = rest.split(END, 1)
    replacement = f"{before}{BEGIN}\n\n{generated}\n{END}{after}"
    if check:
        return replacement == original
    readme_path.write_text(replacement, encoding="utf-8")
    return True
