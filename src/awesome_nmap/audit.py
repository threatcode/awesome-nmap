"""Metadata audit reports for catalog entries.

The audit is advisory: it surfaces missing or stale metadata so maintainers
can prioritize review. It never contacts external services.
"""
from __future__ import annotations

from datetime import date, datetime
from typing import Any

STALE_VERIFICATION_DAYS = 180


def _parse_date(value: Any) -> date | None:
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def audit_metadata(
    entries: list[dict[str, Any]],
    today: date | None = None,
    stale_days: int = STALE_VERIFICATION_DAYS,
) -> list[dict[str, str]]:
    """Return metadata-quality findings for *entries*.

    Each finding is ``{"id", "check", "detail"}``. An empty list means every
    entry carries the expected metadata fields.
    """
    today = today or datetime.now().astimezone().date()
    findings: list[dict[str, str]] = []

    def add(entry: dict[str, Any], check: str, detail: str) -> None:
        findings.append({"id": str(entry.get("id", "<missing-id>")), "check": check, "detail": detail})

    for entry in entries:
        description = entry.get("description")
        if not isinstance(description, str) or len(description.strip()) < 15:
            add(entry, "description", "missing or too-short description")

        tags = entry.get("tags")
        if not isinstance(tags, list) or not tags:
            add(entry, "tags", "no tags recorded")

        upstream = entry.get("upstream")
        if not isinstance(upstream, dict) or upstream.get("license") in (None, ""):
            add(entry, "license", "upstream license unknown or not recorded")

        verification = entry.get("verification")
        status = verification.get("status") if isinstance(verification, dict) else None
        if status in (None, "pending"):
            add(entry, "verification", "resource not yet verified by maintainers")
        elif status == "verified":
            checked = _parse_date(verification.get("checked_on"))
            if checked is not None and (today - checked).days > stale_days:
                add(
                    entry,
                    "verification",
                    f"last verified {checked.isoformat()}, older than {stale_days} days",
                )

        maintenance = entry.get("maintenance")
        m_status = maintenance.get("status") if isinstance(maintenance, dict) else None
        if m_status in (None, "unknown"):
            add(entry, "maintenance", "upstream maintenance status unknown")
        last_verified = _parse_date(
            maintenance.get("last_verified") if isinstance(maintenance, dict) else None
        )
        if last_verified is not None and (today - last_verified).days > stale_days:
            add(
                entry,
                "maintenance",
                f"last upstream check {last_verified.isoformat()}, older than {stale_days} days",
            )

        risk = entry.get("risk")
        if not isinstance(risk, dict) or risk.get("level") in (None, "unknown"):
            add(entry, "risk", "operational risk level unknown")

        if (
            entry.get("type") == "script-reference"
            and entry.get("category") == "nse"
            and not isinstance(entry.get("nse"), dict)
        ):
            add(entry, "nse-metadata", "NSE script reference lacks upstream category metadata")

        metadata = entry.get("metadata")
        if isinstance(metadata, dict) and metadata.get("nmap_required"):
            tags_lower = [str(tag).casefold() for tag in tags] if isinstance(tags, list) else []
            if not any("nmap" in tag or "nse" in tag for tag in tags_lower):
                add(entry, "nmap-relevance", "marked nmap_required but lacks an nmap/nse-related tag")

    return sorted(findings, key=lambda row: (row["id"], row["check"]))
