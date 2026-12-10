from datetime import date

from awesome_nmap.audit import audit_metadata


def _entry(**overrides):
    entry = {
        "id": "sample-entry",
        "name": "Sample Entry",
        "description": "A sufficiently long factual description.",
        "url": "https://example.com",
        "category": "tools",
        "type": "tool",
        "tags": ["sample"],
        "upstream": {"repository": None, "license": "MIT"},
        "metadata": {"platforms": ["linux"], "languages": [], "nmap_required": False},
        "risk": {"level": "low", "requires_authorization": True},
        "maintenance": {"status": "active", "last_verified": "2026-01-01"},
        "verification": {"status": "verified", "checked_on": "2026-01-01"},
    }
    entry.update(overrides)
    return entry


def test_complete_entry_has_no_findings():
    findings = audit_metadata([_entry()], today=date(2026, 6, 1))
    assert findings == []


def test_missing_metadata_is_reported():
    entry = _entry(
        tags=[],
        upstream={"repository": None, "license": None},
        verification={"status": "pending", "checked_on": None},
        maintenance={"status": "unknown", "last_verified": None},
        risk={"level": "unknown", "requires_authorization": False},
    )
    checks = {f["check"] for f in audit_metadata([entry], today=date(2026, 6, 1))}
    assert {"tags", "license", "verification", "maintenance", "risk"} <= checks


def test_stale_dates_are_flagged():
    entry = _entry(
        verification={"status": "verified", "checked_on": "2024-01-01"},
        maintenance={"status": "active", "last_verified": "2024-01-01"},
    )
    findings = audit_metadata([entry], today=date(2026, 6, 1), stale_days=180)
    stale = [f for f in findings if "older than" in f["detail"]]
    assert len(stale) == 2


def test_recent_dates_are_not_stale():
    entry = _entry(
        verification={"status": "verified", "checked_on": "2026-05-01"},
        maintenance={"status": "active", "last_verified": "2026-05-01"},
    )
    findings = audit_metadata([entry], today=date(2026, 6, 1), stale_days=180)
    assert findings == []


def test_nse_script_reference_requires_metadata():
    entry = _entry(category="nse", type="script-reference")
    findings = audit_metadata([entry], today=date(2026, 6, 1))
    assert any(f["check"] == "nse-metadata" for f in findings)

    entry["nse"] = {"script_name": "sample-entry", "upstream_categories": ["safe"]}
    findings = audit_metadata([entry], today=date(2026, 6, 1))
    assert not any(f["check"] == "nse-metadata" for f in findings)


def test_nmap_required_without_relevant_tag_is_flagged():
    entry = _entry(metadata={"platforms": ["linux"], "languages": [], "nmap_required": True})
    findings = audit_metadata([entry], today=date(2026, 6, 1))
    assert any(f["check"] == "nmap-relevance" for f in findings)

    entry["tags"] = ["nmap-addon"]
    findings = audit_metadata([entry], today=date(2026, 6, 1))
    assert not any(f["check"] == "nmap-relevance" for f in findings)
