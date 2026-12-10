from awesome_nmap.catalog import load_catalog, validate_catalog


def test_duplicate_ids_are_reported(project_root):
    entries = load_catalog(project_root / "catalog")
    entries.append(dict(entries[0]))
    errors = validate_catalog(entries, project_root / "schemas" / "catalog-entry.schema.json")
    assert any("duplicate id" in error for error in errors)
