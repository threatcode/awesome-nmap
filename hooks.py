"""MkDocs hook: generate catalog pages from the canonical YAML catalog.

Runs at configuration time so generated pages participate in navigation,
search indexing, and strict-mode link validation.
"""
from __future__ import annotations

import sys
from pathlib import Path


def on_config(config: dict) -> dict:
    root = Path(config["config_file_path"]).parent
    src = root / "src"
    if src.is_dir() and str(src) not in sys.path:
        sys.path.insert(0, str(src))

    from awesome_nmap.catalog import CATALOG_DIR, load_catalog
    from awesome_nmap.docsgen import catalog_nav, write_catalog_pages

    entries = load_catalog(CATALOG_DIR)
    write_catalog_pages(Path(config["docs_dir"]) / "catalog", entries)

    nav = list(config.get("nav") or [])
    nav.append(catalog_nav(entries))
    config["nav"] = nav
    return config
