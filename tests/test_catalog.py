import pytest

from awesome_nmap.catalog import (
    CatalogError,
    catalog_stats,
    discover_catalog_files,
    export_catalog,
    load_catalog,
    load_schema,
    validate_catalog,
)


def test_repository_catalog_is_valid(project_root):
    entries = load_catalog(project_root / "catalog")
    errors = validate_catalog(entries, project_root / "schemas" / "catalog-entry.schema.json")
    assert errors == []
    assert len(entries) >= 10


def test_ids_are_unique(project_root):
    entries = load_catalog(project_root / "catalog")
    ids = [entry["id"] for entry in entries]
    assert len(ids) == len(set(ids))


def test_entries_do_not_claim_verification_without_date(project_root):
    entries = load_catalog(project_root / "catalog")
    assert all(
        entry["verification"]["status"] != "verified" or entry["verification"]["checked_on"]
        for entry in entries
    )


def test_catalog_load_errors(tmp_path):
    with pytest.raises(CatalogError, match="does not exist"):
        discover_catalog_files(tmp_path / "absent")

    broken = tmp_path / "broken"
    broken.mkdir()
    (broken / "bad.yaml").write_text("- id: [broken", encoding="utf-8")
    with pytest.raises(CatalogError, match="Cannot read"):
        load_catalog(broken)

    (broken / "bad.yaml").write_text("name: not-a-list", encoding="utf-8")
    with pytest.raises(CatalogError, match="top-level YAML value must be a list"):
        load_catalog(broken)


def test_schema_load_errors(tmp_path):
    with pytest.raises(CatalogError, match="Cannot load schema"):
        load_schema(tmp_path / "missing.json")
    bad = tmp_path / "bad.json"
    bad.write_text("{not-json", encoding="utf-8")
    with pytest.raises(CatalogError, match="Cannot load schema"):
        load_schema(bad)


def test_semantic_validation_and_duplicate_urls(project_root):
    entries = load_catalog(project_root / "catalog")
    duplicate = dict(entries[0])
    duplicate["id"] = "duplicate-url-resource"
    duplicate["name"] = "Duplicate URL resource"
    entries.append(duplicate)
    errors = validate_catalog(entries, project_root / "schemas" / "catalog-entry.schema.json")
    assert any("duplicate URL" in error for error in errors)
    assert not any("duplicate id" in error for error in errors)

    invalid = dict(entries[0])
    invalid["id"] = "bad-date-entry"
    invalid["verification"] = {"status": "verified", "checked_on": None}
    invalid["maintenance"] = {"status": "unknown", "last_verified": "not-a-date"}
    semantic_errors = validate_catalog([invalid], project_root / "schemas" / "catalog-entry.schema.json")
    assert any("require verification.checked_on" in error for error in semantic_errors)
    assert any("must be YYYY-MM-DD" in error for error in semantic_errors)


def test_stats_and_export_are_deterministic(project_root):
    entries = load_catalog(project_root / "catalog")
    stats = catalog_stats(entries)
    assert sum(stats.values()) == len(entries)
    exported = export_catalog(entries)
    assert exported == sorted(exported, key=lambda row: (row["category"], row["name"].casefold()))
    assert all("_source_file" not in item for item in exported)
