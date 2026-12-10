"""Optional external URL checker. This module never executes linked content."""
from __future__ import annotations

import concurrent.futures
import urllib.error
import urllib.request
from typing import Any

USER_AGENT = "awesome-nmap-catalog-link-check/0.1 (+https://github.com/threatcode/awesome-nmap)"


def _check_one(entry: dict[str, Any], timeout: float, retries: int) -> dict[str, str]:
    url = entry["url"]
    last_error = "unknown error"
    for attempt in range(retries + 1):
        for method in ("HEAD", "GET"):
            request = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT, "Range": "bytes=0-0"})
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    return {"id": entry["id"], "url": url, "status": str(response.status), "result": "ok", "detail": method}
            except urllib.error.HTTPError as exc:
                # HEAD is frequently blocked; GET is the fallback. 4xx/5xx on GET is reported.
                last_error = f"HTTP {exc.code}"
                if method == "HEAD" and exc.code in {403, 405, 501}:
                    continue
                if method == "HEAD":
                    continue
                break
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_error = str(exc)
                if method == "HEAD":
                    continue
                break
        if attempt < retries:
            continue
    return {"id": entry["id"], "url": url, "status": "error", "result": "failed", "detail": last_error[:240]}


def check_links(entries: list[dict[str, Any]], timeout: float = 12.0, workers: int = 6, retries: int = 1) -> list[dict[str, str]]:
    if timeout <= 0 or workers < 1 or retries < 0:
        raise ValueError("timeout and workers must be positive; retries must be non-negative")
    results: list[dict[str, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(_check_one, entry, timeout, retries) for entry in entries]
        for future in concurrent.futures.as_completed(futures):
            results.append(future.result())
    return sorted(results, key=lambda row: row["id"])
