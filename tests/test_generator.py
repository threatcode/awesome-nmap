from pathlib import Path

from awesome_nmap.catalog import load_catalog
from awesome_nmap.generator import render_catalog, update_readme


def test_render_is_deterministic(project_root):
    entries = load_catalog(project_root / "catalog")
    first = render_catalog(entries)
    second = render_catalog(list(reversed(entries)))
    assert first == second


def test_checked_in_readme_is_current(project_root):
    entries = load_catalog(project_root / "catalog")
    assert update_readme(project_root / "README.md", render_catalog(entries), check=True)


def test_generator_rejects_missing_markers(tmp_path: Path):
    readme = tmp_path / "README.md"
    readme.write_text("# Missing markers\n", encoding="utf-8")
    try:
        update_readme(readme, "generated")
    except ValueError as exc:
        assert "must contain exactly one" in str(exc)
    else:
        raise AssertionError("expected ValueError")
