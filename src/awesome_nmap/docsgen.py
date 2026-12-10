"""Generate MkDocs catalog pages from the canonical YAML catalog.

Pages are rendered deterministically at documentation build time; they are
never edited by hand and are not committed to the repository.
"""
from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

from .generator import CATEGORY_TITLES

GENERATED_NOTE = "*Generated from `catalog/*.yaml` — do not edit this page directly.*"


def _category_title(category: str) -> str:
    return CATEGORY_TITLES.get(category, category.title())


def _sorted_entries(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(entries, key=lambda e: e.get("name", "").casefold())


def _categories(entries: list[dict[str, Any]]) -> list[str]:
    return sorted(
        {e.get("category", "other") for e in entries},
        key=lambda c: _category_title(c).casefold(),
    )


def _verification_label(entry: dict[str, Any]) -> str:
    verification = entry.get("verification", {})
    status = verification.get("status", "pending")
    checked = verification.get("checked_on")
    return f"{status} ({checked})" if checked else status


def _risk_label(entry: dict[str, Any]) -> str:
    risk = entry.get("risk", {})
    level = risk.get("level", "unknown")
    auth = "authorization required" if risk.get("requires_authorization") else "no authorization flag"
    return f"{level} ({auth})"


def render_index(entries: list[dict[str, Any]]) -> str:
    lines = [
        "# Catalog",
        "",
        "This section is generated from the canonical YAML files in `catalog/`.",
        "Every page mirrors the same data that produces the README catalog block.",
        "",
        f"Total entries: **{len(entries)}**",
        "",
        "| Category | Entries |",
        "|---|---|",
    ]
    for category in _categories(entries):
        count = sum(1 for e in entries if e.get("category") == category)
        lines.append(f"| [{_category_title(category)}]({category}.md) | {count} |")
    lines += ["", GENERATED_NOTE, ""]
    return "\n".join(lines)


def render_category_page(category: str, entries: list[dict[str, Any]]) -> str:
    items = _sorted_entries([e for e in entries if e.get("category") == category])
    lines = [
        f"# {_category_title(category)}",
        "",
        f"{len(items)} catalog entr{'y' if len(items) == 1 else 'ies'} in this category.",
        "",
    ]
    for item in items:
        lines.append(
            f"- [{item.get('name', 'Unnamed')}]"
            f"(entries/{item.get('id', '')}.md) — {item.get('description', '').strip()} "
            f"(risk: `{_risk_label(item)}`; verification: `{_verification_label(item)}`)"
        )
    lines += ["", GENERATED_NOTE, ""]
    return "\n".join(lines)


def render_entry_page(entry: dict[str, Any]) -> str:
    lines = [
        f"# {entry.get('name', 'Unnamed')}",
        "",
        entry.get("description", "").strip(),
        "",
        f"- **Canonical URL:** <{entry.get('url', '')}>",
        f"- **Category:** {_category_title(str(entry.get('category', '')))}",
        f"- **Type:** `{entry.get('type', 'unknown')}`",
    ]
    upstream = entry.get("upstream") or {}
    repository = upstream.get("repository")
    if repository:
        lines.append(f"- **Upstream repository:** <{repository}>")
    license_name = upstream.get("license")
    lines.append(f"- **Upstream license:** {license_name or 'unknown'}")
    metadata = entry.get("metadata") or {}
    platforms = metadata.get("platforms") or []
    languages = metadata.get("languages") or []
    lines.append(f"- **Platforms:** {', '.join(platforms) if platforms else 'not specified'}")
    lines.append(f"- **Languages:** {', '.join(languages) if languages else 'not specified'}")
    lines.append(f"- **Nmap required:** {'yes' if metadata.get('nmap_required') else 'no'}")
    lines.append(f"- **Risk:** {_risk_label(entry)}")
    nse = entry.get("nse")
    if isinstance(nse, dict):
        categories = ", ".join(nse.get("upstream_categories") or [])
        service = nse.get("service") or "any"
        protocol = nse.get("protocol") or "tcp/udp"
        lines.append(f"- **NSE script:** `{nse.get('script_name', '')}`")
        lines.append(f"- **Upstream NSE categories:** {categories}")
        lines.append(f"- **Service / protocol:** {service} / {protocol}")
    lines.append(f"- **Verification:** {_verification_label(entry)}")
    maintenance = entry.get("maintenance") or {}
    last_verified = maintenance.get("last_verified")
    maintenance_label = maintenance.get("status", "unknown")
    lines.append(
        f"- **Maintenance:** {maintenance_label}"
        + (f" (last verified {last_verified})" if last_verified else "")
    )
    tags = entry.get("tags") or []
    if tags:
        lines.append(f"- **Tags:** {', '.join(f'`{tag}`' for tag in tags)}")
    lines += ["", GENERATED_NOTE, ""]
    return "\n".join(lines)


def write_catalog_pages(base_dir: Path, entries: list[dict[str, Any]]) -> list[Path]:
    """Write generated catalog pages under *base_dir*; return written paths.

    The whole *base_dir* tree is treated as generated output and is removed
    before writing so renamed or deleted catalog entries do not leave stale
    pages behind.
    """
    if base_dir.exists():
        shutil.rmtree(base_dir)
    written: list[Path] = []

    def write(relative: str, content: str) -> None:
        path = base_dir / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written.append(path)

    write("index.md", render_index(entries))
    for category in _categories(entries):
        write(f"{category}.md", render_category_page(category, entries))
    for entry in _sorted_entries(entries):
        entry_id = str(entry.get("id", ""))
        if entry_id:
            write(f"entries/{entry_id}.md", render_entry_page(entry))
    return written


def catalog_nav(entries: list[dict[str, Any]]) -> dict[str, Any]:
    """Return the MkDocs nav fragment for the generated catalog pages."""
    children: list[Any] = [{"Overview": "catalog/index.md"}]
    for category in _categories(entries):
        children.append({_category_title(category): f"catalog/{category}.md"})
    children.append(
        {
            "Entries": {
                str(entry.get("name", entry.get("id", "entry"))): f"catalog/entries/{entry.get('id')}.md"
                for entry in _sorted_entries(entries)
                if entry.get("id")
            }
        }
    )
    return {"Catalog": children}
