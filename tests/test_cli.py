import json
import sys

import pytest

from awesome_nmap.cli import build_parser, main


def _args(project_root, *parts):
    return build_parser().parse_args(
        [*parts, "--catalog-dir", str(project_root / "catalog"), "--schema", str(project_root / "schemas" / "catalog-entry.schema.json")]
    )


def test_cli_has_catalog_commands():
    parser = build_parser()
    args = parser.parse_args(["search", "xml"])
    assert args.command == "search"
    assert args.query == "xml"


def test_cli_has_no_scan_command():
    parser = build_parser()
    choices = parser._subparsers._group_actions[0].choices
    assert "scan" not in choices
    assert "nse-run" not in choices


def test_validate_and_list_commands(project_root, capsys):
    args = _args(project_root, "validate")
    assert args.func(args) == 0
    assert "Catalog valid" in capsys.readouterr().out

    args = _args(project_root, "list", "tools")
    assert args.func(args) == 0
    assert "masscan" in capsys.readouterr().out

    args = _args(project_root, "list")
    assert args.func(args) == 0
    assert "nmap-official" in capsys.readouterr().out


def test_search_found_and_missing(project_root, capsys):
    args = _args(project_root, "search", "xml")
    assert args.func(args) == 0
    assert "nmap-xml" in capsys.readouterr().out

    args = _args(project_root, "search", "no-such-resource")
    assert args.func(args) == 1


def test_show_found_and_missing(project_root, capsys):
    args = _args(project_root, "show", "nmap-official")
    assert args.func(args) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["id"] == "nmap-official"

    args = _args(project_root, "show", "missing")
    assert args.func(args) == 1
    assert "No catalog entry" in capsys.readouterr().err


def test_export_to_file_and_stdout(project_root, tmp_path, capsys):
    output = tmp_path / "catalog.json"
    args = _args(project_root, "export", "--output", str(output))
    assert args.func(args) == 0
    data = json.loads(output.read_text())
    assert len(data) >= 10
    capsys.readouterr()

    args = _args(project_root, "export")
    assert args.func(args) == 0
    assert json.loads(capsys.readouterr().out)


def test_generate_write_and_check(project_root, tmp_path, capsys):
    readme = tmp_path / "README.md"
    readme.write_text((project_root / "README.md").read_text())
    args = _args(project_root, "generate", "--readme", str(readme))
    assert args.func(args) == 0
    assert "Updated" in capsys.readouterr().out

    args = _args(project_root, "generate", "--readme", str(readme), "--check")
    assert args.func(args) == 0
    assert "up to date" in capsys.readouterr().out


def test_load_or_exit_for_missing_catalog(project_root, capsys):
    args = build_parser().parse_args(["validate", "--catalog-dir", str(project_root / "missing")])
    with pytest.raises(SystemExit) as exc:
        args.func(args)
    assert exc.value.code == 2
    assert "does not exist" in capsys.readouterr().err


def test_links_command_with_mocked_checker(project_root, tmp_path, capsys, monkeypatch):
    from awesome_nmap import linkcheck

    def fake_check(entries, **kwargs):
        return [{"id": entries[0]["id"], "url": entries[0]["url"], "status": "200", "result": "ok", "detail": "HEAD"}]

    monkeypatch.setattr(linkcheck, "check_links", fake_check)
    report = tmp_path / "links.json"
    args = _args(project_root, "check-links", "--json", str(report))
    assert args.func(args) == 0
    assert json.loads(report.read_text())[0]["result"] == "ok"
    assert "1 ok" in capsys.readouterr().out

    def failing_check(entries, **kwargs):
        return [{"id": "x", "url": "https://invalid.example", "status": "error", "result": "failed", "detail": "not found"}]

    monkeypatch.setattr(linkcheck, "check_links", failing_check)
    args = _args(project_root, "check-links")
    assert args.func(args) == 1


def test_links_command_validation_error(project_root, capsys, monkeypatch):
    from awesome_nmap import linkcheck

    def bad_options(*args, **kwargs):
        raise ValueError("bad options")

    monkeypatch.setattr(linkcheck, "check_links", bad_options)
    args = _args(project_root, "check-links")
    assert args.func(args) == 2
    assert "bad options" in capsys.readouterr().err


def test_main_dispatches(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["awesome-nmap", "--help"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 0
