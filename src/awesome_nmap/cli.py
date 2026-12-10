"""Command-line interface for managing the Awesome Nmap catalog."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .catalog import CATALOG_DIR, CatalogError, export_catalog, load_catalog, validate_catalog
from .generator import render_catalog, update_readme

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"


def _load_or_exit(catalog_dir: Path) -> list[dict[str, Any]]:
    try:
        return load_catalog(catalog_dir)
    except CatalogError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc


def cmd_validate(args: argparse.Namespace) -> int:
    entries = _load_or_exit(args.catalog_dir)
    errors = validate_catalog(entries, args.schema)
    if errors:
        print("Catalog validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Catalog valid: {len(entries)} entries across {len({e['category'] for e in entries})} categories.")
    return 0


def cmd_generate(args: argparse.Namespace) -> int:
    entries = _load_or_exit(args.catalog_dir)
    errors = validate_catalog(entries, args.schema)
    if errors:
        print("Cannot generate README; catalog validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    try:
        matches = update_readme(args.readme, render_catalog(entries), check=args.check)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.check:
        if not matches:
            print("README generated block is out of date. Run `awesome-nmap generate`.")
            return 1
        print("README generated block is up to date.")
    else:
        print(f"Updated {args.readme}.")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    entries = _load_or_exit(args.catalog_dir)
    selected = [e for e in entries if args.category is None or e.get("category") == args.category]
    for item in sorted(selected, key=lambda e: (e.get("category", ""), e.get("name", "").casefold())):
        print(f"{item['id']}	{item['category']}	{item['name']}")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    entries = _load_or_exit(args.catalog_dir)
    needle = args.query.casefold()
    found = [e for e in entries if needle in " ".join([e.get("name", ""), e.get("description", ""), e.get("id", ""), " ".join(e.get("tags", []))]).casefold()]
    for item in sorted(found, key=lambda e: (e.get("category", ""), e.get("name", "").casefold())):
        print(f"{item['id']}	{item['name']}	{item['url']}")
    return 0 if found else 1


def cmd_show(args: argparse.Namespace) -> int:
    entries = _load_or_exit(args.catalog_dir)
    item = next((e for e in entries if e.get("id") == args.entry_id), None)
    if item is None:
        print(f"No catalog entry found with id: {args.entry_id}", file=sys.stderr)
        return 1
    print(json.dumps({k: v for k, v in item.items() if not k.startswith("_")}, indent=2, ensure_ascii=False))
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    entries = _load_or_exit(args.catalog_dir)
    errors = validate_catalog(entries, args.schema)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    payload = json.dumps(export_catalog(entries), indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(payload, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        sys.stdout.write(payload)
    return 0


def cmd_links(args: argparse.Namespace) -> int:
    from .linkcheck import check_links

    entries = _load_or_exit(args.catalog_dir)
    if args.only_verified:
        entries = [e for e in entries if e.get("verification", {}).get("status") == "verified"]
    print(f"Checking {len(entries)} URLs. This contacts external websites; no scans are run.")
    try:
        results = check_links(entries, timeout=args.timeout, workers=args.workers, retries=args.retries)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    for row in results:
        print(f"{row['result'].upper():6} {row['id']} {row['status']} {row['detail']}")
    failed = [row for row in results if row["result"] != "ok"]
    if args.json:
        args.json.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote report to {args.json}")
    print(f"Link check complete: {len(results) - len(failed)} ok, {len(failed)} failed.")
    return 1 if failed else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="awesome-nmap", description="Manage the Awesome Nmap resource catalog (no scanning functionality).")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_catalog_args(p: argparse.ArgumentParser) -> None:
        p.add_argument("--catalog-dir", type=Path, default=CATALOG_DIR)
        p.add_argument("--schema", type=Path, default=ROOT / "schemas" / "catalog-entry.schema.json")

    p = sub.add_parser("validate", help="validate catalog YAML and metadata")
    add_catalog_args(p)
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("generate", help="generate the README catalog section")
    add_catalog_args(p)
    p.add_argument("--readme", type=Path, default=README)
    p.add_argument("--check", action="store_true", help="check generated output without writing")
    p.set_defaults(func=cmd_generate)

    p = sub.add_parser("list", help="list catalog entries")
    add_catalog_args(p)
    p.add_argument("category", nargs="?", help="optional category filter")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("search", help="search names, descriptions, IDs, and tags")
    add_catalog_args(p)
    p.add_argument("query")
    p.set_defaults(func=cmd_search)

    p = sub.add_parser("show", help="show one entry as JSON")
    add_catalog_args(p)
    p.add_argument("entry_id")
    p.set_defaults(func=cmd_show)

    p = sub.add_parser("export", help="export the validated catalog as JSON")
    add_catalog_args(p)
    p.add_argument("--format", choices=["json"], default="json")
    p.add_argument("--output", type=Path)
    p.set_defaults(func=cmd_export)

    p = sub.add_parser("check-links", help="check catalog URLs (external network requests)")
    add_catalog_args(p)
    p.add_argument("--only-verified", action="store_true", help="only check entries already marked verified")
    p.add_argument("--timeout", type=float, default=12.0)
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--retries", type=int, default=1)
    p.add_argument("--json", type=Path, help="write JSON report")
    p.set_defaults(func=cmd_links)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    raise SystemExit(args.func(args))
