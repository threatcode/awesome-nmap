"""Catalog loading, validation, and serialization."""
from __future__ import annotations

import json
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml
from jsonschema import Draft202012Validator, FormatChecker

# Catalog data ships inside the package (synced from the contributor-facing
# catalog/ and schemas/ directories by scripts/sync_data.py).
DATA_DIR = Path(__file__).resolve().parent / "data"
SCHEMA_PATH = DATA_DIR / "schemas" / "catalog-entry.schema.json"
CATALOG_DIR = DATA_DIR / "catalog"


class CatalogError(Exception):
    """Raised for invalid or unreadable catalog data."""


def load_schema(schema_path: Path = SCHEMA_PATH) -> dict[str, Any]:
    try:
        return json.loads(schema_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CatalogError(f"Cannot load schema {schema_path}: {exc}") from exc


def discover_catalog_files(catalog_dir: Path = CATALOG_DIR) -> list[Path]:
    if not catalog_dir.exists():
        raise CatalogError(f"Catalog directory does not exist: {catalog_dir}")
    return sorted(p for p in catalog_dir.glob("*.yaml") if p.name != "README.yaml")


def load_catalog(catalog_dir: Path = CATALOG_DIR) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for path in discover_catalog_files(catalog_dir):
        try:
            raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (OSError, yaml.YAMLError) as exc:
            raise CatalogError(f"Cannot read {path}: {exc}") from exc
        if raw is None:
            raw = []
        if not isinstance(raw, list):
            raise CatalogError(f"{path}: top-level YAML value must be a list")
        for index, item in enumerate(raw):
            if not isinstance(item, dict):
                raise CatalogError(f"{path}: entry #{index + 1} must be a mapping")
            item = dict(item)
            item["_source_file"] = path.name
            entries.append(item)
    return entries


def _validate_semantics(entry: dict[str, Any], location: str) -> list[str]:
    errors: list[str] = []
    url = entry.get("url")
    if isinstance(url, str):
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"{location}: url must be an absolute http(s) URL")
    verification = entry.get("verification", {})
    if isinstance(verification, dict):
        status = verification.get("status")
        checked = verification.get("checked_on")
        if status == "verified" and not checked:
            errors.append(f"{location}: verified entries require verification.checked_on")
        if status != "verified" and checked is not None:
            errors.append(f"{location}: verification.checked_on must be null unless status is verified")
    maintenance = entry.get("maintenance", {})
    if isinstance(maintenance, dict) and maintenance.get("last_verified"):
        try:
            date.fromisoformat(maintenance["last_verified"])
        except (TypeError, ValueError):
            errors.append(f"{location}: maintenance.last_verified must be YYYY-MM-DD or null")
    nse = entry.get("nse")
    is_script_reference = entry.get("type") == "script-reference"
    if is_script_reference and entry.get("category") == "nse" and not isinstance(nse, dict):
        errors.append(f"{location}: NSE script references require an nse metadata block")
    if isinstance(nse, dict):
        if entry.get("category") != "nse":
            errors.append(f"{location}: nse metadata is only allowed for category 'nse'")
        if is_script_reference:
            script_name = nse.get("script_name")
            if isinstance(script_name, str) and script_name != entry.get("id"):
                errors.append(
                    f"{location}: nse.script_name '{script_name}' must match entry id '{entry.get('id')}'"
                )
    elif nse is not None:
        errors.append(f"{location}: nse must be a mapping or null")
    return errors


def validate_catalog(entries: list[dict[str, Any]], schema_path: Path = SCHEMA_PATH) -> list[str]:
    schema = load_schema(schema_path)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors: list[str] = []
    ids: dict[str, str] = {}
    urls: dict[str, list[str]] = defaultdict(list)
    for entry in entries:
        source = entry.get("_source_file", "<unknown>")
        entry_id = entry.get("id", "<missing-id>")
        location = f"{source}:{entry_id}"
        for issue in validator.iter_errors({k: v for k, v in entry.items() if not k.startswith("_")}):
            path = ".".join(str(part) for part in issue.absolute_path) or "entry"
            errors.append(f"{location}: {path}: {issue.message}")
        errors.extend(_validate_semantics(entry, location))
        if isinstance(entry.get("id"), str):
            if entry["id"] in ids:
                errors.append(f"{location}: duplicate id also found in {ids[entry['id']]}")
            else:
                ids[entry["id"]] = source
        if isinstance(entry.get("url"), str):
            urls[entry["url"].rstrip("/")].append(location)
    for url, locations in sorted(urls.items()):
        if len(locations) > 1:
            errors.append(f"duplicate URL {url}: {', '.join(locations)}")
    return sorted(errors)


def catalog_stats(entries: list[dict[str, Any]]) -> dict[str, int]:
    stats: dict[str, int] = defaultdict(int)
    for entry in entries:
        stats[entry.get("category", "unknown")] += 1
    return dict(sorted(stats.items()))


def export_catalog(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {key: value for key, value in entry.items() if not key.startswith("_")}
        for entry in sorted(entries, key=lambda item: (item.get("category", ""), item.get("name", "").casefold()))
    ]
