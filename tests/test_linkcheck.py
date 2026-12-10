import urllib.error

import pytest

from awesome_nmap.linkcheck import _check_one, check_links


class FakeResponse:
    status = 200

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def _entry(entry_id="test"):
    return {"id": entry_id, "url": "https://example.org"}


def test_head_success(monkeypatch):
    import awesome_nmap.linkcheck as module

    monkeypatch.setattr(module.urllib.request, "urlopen", lambda *args, **kwargs: FakeResponse())
    result = _check_one(_entry(), timeout=1, retries=0)
    assert result["result"] == "ok"
    assert result["detail"] == "HEAD"


def test_head_blocked_falls_back_to_get(monkeypatch):
    import awesome_nmap.linkcheck as module

    calls = []

    def fake_urlopen(request, timeout):
        calls.append(request.get_method())
        if request.get_method() == "HEAD":
            raise urllib.error.HTTPError(request.full_url, 405, "not allowed", None, None)
        return FakeResponse()

    monkeypatch.setattr(module.urllib.request, "urlopen", fake_urlopen)
    result = _check_one(_entry(), timeout=1, retries=0)
    assert result["result"] == "ok"
    assert calls == ["HEAD", "GET"]
    assert result["detail"] == "GET"


def test_link_failures_are_reported_and_retried(monkeypatch):
    import awesome_nmap.linkcheck as module

    calls = []

    def fake_urlopen(request, timeout):
        calls.append(request.get_method())
        raise urllib.error.URLError("offline")

    monkeypatch.setattr(module.urllib.request, "urlopen", fake_urlopen)
    result = _check_one(_entry(), timeout=1, retries=1)
    assert result["result"] == "failed"
    assert len(calls) == 4


def test_check_links_sorts_and_validates_options(monkeypatch):
    import awesome_nmap.linkcheck as module

    monkeypatch.setattr(module, "_check_one", lambda entry, timeout, retries: {"id": entry["id"]})
    results = check_links([_entry("z"), _entry("a")])
    assert [row["id"] for row in results] == ["a", "z"]
    with pytest.raises(ValueError):
        check_links([], timeout=0)
    with pytest.raises(ValueError):
        check_links([], workers=0)
    with pytest.raises(ValueError):
        check_links([], retries=-1)
