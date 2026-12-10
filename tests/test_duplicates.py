from awesome_nmap.duplicates import find_duplicates, normalize_url


def _entry(entry_id, url, name=None, repository=None):
    return {
        "id": entry_id,
        "name": name or entry_id,
        "url": url,
        "upstream": {"repository": repository, "license": None},
    }


def test_normalize_url_collapses_equivalent_forms():
    assert normalize_url("HTTPS://Example.com:443/path/") == normalize_url("https://example.com/path")
    assert normalize_url("http://example.com:80") == "http://example.com/"
    assert normalize_url("https://example.com/a?utm_source=x&b=1") == "https://example.com/a?b=1"


def test_normalize_url_preserves_distinct_resources():
    assert normalize_url("https://example.com/a") != normalize_url("https://example.com/b")
    assert normalize_url("https://example.com/x?id=1") != normalize_url("https://example.com/x?id=2")


def test_find_duplicates_detects_ids_urls_names_and_repos():
    entries = [
        _entry("alpha", "https://example.com/docs", "Alpha Docs", "https://github.com/org/project"),
        _entry("beta", "https://example.com/docs/", "Beta Docs", "https://github.com/org/project"),
        _entry("alpha", "https://other.example.com", "Gamma", "https://github.com/org/other"),
        _entry("delta", "https://other.example.com", "Delta", None),
    ]
    findings = find_duplicates(entries)
    kinds = {(f["kind"], f["key"]) for f in findings}
    assert ("id", "alpha") in kinds
    assert ("url", "https://example.com/docs") in kinds
    assert ("upstream.repository", "https://github.com/org/project") in kinds
    assert not any(kind == "name" for kind, _ in kinds)


def test_find_duplicates_clean_catalog_has_no_findings():
    entries = [
        _entry("one", "https://a.example.com", "One"),
        _entry("two", "https://b.example.com", "Two", "https://github.com/org/two"),
    ]
    assert find_duplicates(entries) == []
