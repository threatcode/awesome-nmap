"""Sync catalog data into the package data directory for distribution."""
from __future__ import annotations

import argparse
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "src" / "awesome_nmap" / "data"

# contributor-facing sources -> paths relative to DATA_DIR
SOURCES = {
    ROOT / "schemas" / "catalog-entry.schema.json": Path("schemas") / "catalog-entry.schema.json",
}


def _catalog_pairs() -> list[tuple[Path, Path]]:
    catalog_dir = ROOT / "catalog"
    return [(p, Path("catalog") / p.name) for p in sorted(catalog_dir.glob("*.yaml"))]


def _all_pairs() -> list[tuple[Path, Path]]:
    return list(SOURCES.items()) + _catalog_pairs()


def sync() -> None:
    for src, rel in _all_pairs():
        dst = DATA_DIR / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
    print(f"Synced {_count_files()} data file(s) into {DATA_DIR.relative_to(ROOT)}")


def check() -> int:
    problems: list[str] = []
    expected = {DATA_DIR / rel for _, rel in _all_pairs()}
    actual = {p for p in DATA_DIR.rglob("*") if p.is_file()} if DATA_DIR.exists() else set()
    for path in sorted(expected - actual):
        problems.append(f"missing packaged data file: {path.relative_to(DATA_DIR)}")
    for path in sorted(actual - expected):
        problems.append(f"unexpected packaged data file: {path.relative_to(DATA_DIR)}")
    for src, rel in _all_pairs():
        dst = DATA_DIR / rel
        if dst.exists() and not filecmp.cmp(src, dst, shallow=False):
            problems.append(f"out of sync: {rel} (run `python scripts/sync_data.py`)")
    if problems:
        print("Packaged catalog data is out of sync:")
        for p in problems:
            print(f"- {p}")
        return 1
    print("Packaged catalog data is in sync.")
    return 0


def _count_files() -> int:
    return len(_all_pairs())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify data is in sync without writing")
    args = parser.parse_args()
    if args.check:
        return check()
    sync()
    return 0


if __name__ == "__main__":
    sys.exit(main())
