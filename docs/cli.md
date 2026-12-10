# CLI reference

The `awesome-nmap` package ships a catalog CLI (also installed as `anmap`). It manages catalog data only: it never runs Nmap, executes NSE scripts, or contacts targets. The only command that contacts external sites is `check-links`, and it is never part of the default validation suite.

All catalog commands accept `--catalog-dir` and `--schema` overrides for testing against alternate data.

## Commands

### `version`

```bash
awesome-nmap version
```

Prints the installed package version.

### `validate`

```bash
awesome-nmap validate
```

Loads every `catalog/*.yaml` file, checks each entry against `schemas/catalog-entry.schema.json`, verifies semantic rules (verification dates, NSE metadata consistency, URL shape), and reports duplicate IDs and URLs. Exits nonzero on any error.

### `list`

```bash
awesome-nmap list            # all entries
awesome-nmap list tools      # one category
awesome-nmap list nse --json # JSON output
```

Lists entries sorted by category and name. `--json` emits the full entry objects.

### `search`

```bash
awesome-nmap search http
awesome-nmap search tls --json
```

Searches names, descriptions, IDs, and tags (case-insensitive substring match). Exits `1` when nothing matches.

### `show`

```bash
awesome-nmap show nmap-official
```

Prints one entry as indented JSON.

### `export`

```bash
awesome-nmap export                          # JSON to stdout
awesome-nmap export --format yaml            # YAML to stdout
awesome-nmap export --format json --output catalog.json
```

Exports the validated, sorted catalog. The catalog must pass validation first.

### `generate`

```bash
awesome-nmap generate            # rewrite README generated block
awesome-nmap generate --check    # verify README is current (CI mode)
awesome-nmap generate --readme PATH
awesome-nmap generate --output PATH
```

Renders the `<!-- BEGIN/END AUTO-GENERATED CATALOG -->` block in `README.md` deterministically from the catalog. `--check` exits `1` when the checked-in README is stale.

### `duplicates`

```bash
awesome-nmap duplicates
awesome-nmap duplicates --json
```

Reports duplicate IDs, canonicalized URLs, upstream repository URLs, and names. URL normalization lowercases scheme/host, drops default ports, fragments, trailing slashes, and common tracking parameters without merging distinct resources. Shared upstream repositories (for example, all official NSE scripts pointing at `github.com/nmap/nmap`) are reported as informational findings; the command exits nonzero only for ID, URL, or name collisions.

### `audit`

```bash
awesome-nmap audit metadata
awesome-nmap audit metadata --json --stale-days 90
```

Produces an advisory metadata-quality report: missing descriptions or tags, unknown licenses, unverified resources, stale verification dates, unknown maintenance status, missing risk data, missing NSE metadata, and `nmap_required` entries lacking an Nmap-related tag. The report never contacts external services and always exits `0`.

### `check-links`

```bash
awesome-nmap check-links --only-verified --timeout 12 --workers 4 --json report.json
```

Checks catalog URLs over HTTP(S) with HEAD-then-GET fallback, retries, timeouts, and bounded concurrency. This is the only network-touching command. A failed or unreachable link is a signal for manual review, not proof that a resource is dead; rate limits and bot protection produce false failures.

## Script wrappers

Thin wrappers live in `scripts/` for callers that prefer file-based entry points:

```bash
python scripts/validate_catalog.py
python scripts/generate_readme.py --check
python scripts/check_links.py --only-verified
python scripts/detect_duplicates.py
python scripts/audit_metadata.py
```

They require the package to be installed (`pip install -e .`) and forward all arguments to the corresponding CLI command.

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Success (or advisory report completed) |
| `1` | Validation, generation-check, search-miss, link-check, or duplicate findings |
| `2` | Operational error (unreadable catalog, bad options) |
