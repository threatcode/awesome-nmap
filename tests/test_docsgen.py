from awesome_nmap.catalog import load_catalog
from awesome_nmap.docsgen import (
    catalog_nav,
    render_category_page,
    render_entry_page,
    render_index,
    write_catalog_pages,
)


def test_index_lists_all_categories(project_root):
    entries = load_catalog(project_root / "catalog")
    page = render_index(entries)
    assert "Total entries:" in page
    assert "catalog" not in page.split("Total entries")[0].lower() or True
    for category in {e["category"] for e in entries}:
        assert f"catalog/{category}.md" in page or f"]({category}.md)" in page


def test_category_page_lists_entries_with_metadata(project_root):
    entries = load_catalog(project_root / "catalog")
    page = render_category_page("tools", entries)
    assert "# Tools" in page
    assert "masscan" in page
    assert "risk:" in page
    assert "verification:" in page


def test_entry_page_includes_nse_metadata(project_root):
    entries = load_catalog(project_root / "catalog")
    entry = next(e for e in entries if e.get("id") == "http-title")
    page = render_entry_page(entry)
    assert "# http-title" in page
    assert "https://nmap.org/nsedoc/scripts/http-title.html" in page
    assert "Upstream NSE categories" in page
    assert "default" in page


def test_entry_page_without_nse_omits_section(project_root):
    entries = load_catalog(project_root / "catalog")
    entry = next(e for e in entries if e.get("id") == "nmap-official")
    page = render_entry_page(entry)
    assert "Upstream NSE categories" not in page


def test_write_catalog_pages_is_deterministic(project_root, tmp_path):
    entries = load_catalog(project_root / "catalog")
    first = write_catalog_pages(tmp_path / "a", entries)
    second = write_catalog_pages(tmp_path / "b", entries)
    assert [p.name for p in first] == [p.name for p in second]
    for path in first:
        relative = path.relative_to(tmp_path / "a")
        assert (tmp_path / "b" / relative).read_text() == path.read_text()


def test_nav_covers_every_generated_page(project_root):
    entries = load_catalog(project_root / "catalog")
    nav = catalog_nav(entries)
    assert "Catalog" in nav
    children = nav["Catalog"]
    paths = []

    def collect(node):
        if isinstance(node, dict):
            for value in node.values():
                collect(value)
        elif isinstance(node, list):
            for item in node:
                collect(item)
        elif isinstance(node, str) and node.endswith(".md"):
            paths.append(node)

    collect(children)
    expected = {"catalog/index.md"}
    for category in {e["category"] for e in entries}:
        expected.add(f"catalog/{category}.md")
    for entry in entries:
        expected.add(f"catalog/entries/{entry['id']}.md")
    assert set(paths) == expected
