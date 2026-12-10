"""Duplicate and near-duplicate detection for catalog entries."""
from __future__ import annotations

from typing import Any
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

TRACKING_PARAMS = {
    "fbclid",
    "gclid",
    "mc_cid",
    "mc_eid",
    "ref",
    "ref_src",
}

DEFAULT_PORTS = {"http": 80, "https": 443}


def normalize_url(url: str) -> str:
    """Return a canonical form of *url* for duplicate comparison.

    Normalization is deliberately conservative: scheme and host are lowercased,
    default ports and fragments are removed, trailing slashes are collapsed,
    and common tracking query parameters are dropped. Distinct paths and
    non-tracking query parameters are preserved so different resources are
    not merged accidentally.
    """
    parsed = urlparse(url.strip())
    scheme = parsed.scheme.lower()
    hostname = (parsed.hostname or "").lower()
    port = parsed.port
    if port is not None and DEFAULT_PORTS.get(scheme) == port:
        port = None
    netloc = hostname
    if port is not None:
        netloc = f"{netloc}:{port}"
    path = parsed.path.rstrip("/") or "/"
    query_pairs = sorted(
        (key, value)
        for key, value in parse_qsl(parsed.query, keep_blank_values=True)
        if key.lower() not in TRACKING_PARAMS
        and not key.lower().startswith("utm_")
    )
    query = urlencode(query_pairs)
    return urlunparse((scheme, netloc, path, "", query, ""))


def _group_by(entries: list[dict[str, Any]], key_fn) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for entry in entries:
        value = key_fn(entry)
        if isinstance(value, str) and value:
            groups.setdefault(value, []).append(str(entry.get("id", "<missing-id>")))
    return {key: sorted(ids) for key, ids in groups.items() if len(ids) > 1}


def find_duplicates(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return duplicate findings across IDs, URLs, repositories, and names."""
    findings: list[dict[str, Any]] = []
    checks = [
        ("id", lambda entry: entry.get("id") if isinstance(entry.get("id"), str) else None),
        (
            "url",
            lambda entry: normalize_url(entry["url"]) if isinstance(entry.get("url"), str) else None,
        ),
        (
            "upstream.repository",
            lambda entry: normalize_url(entry["upstream"]["repository"])
            if isinstance(entry.get("upstream"), dict)
            and isinstance(entry["upstream"].get("repository"), str)
            else None,
        ),
        (
            "name",
            lambda entry: entry.get("name", "").strip().casefold()
            if isinstance(entry.get("name"), str)
            else None,
        ),
    ]
    for kind, key_fn in checks:
        for key, ids in sorted(_group_by(entries, key_fn).items()):
            findings.append({"kind": kind, "key": key, "entries": ids})
    return findings
