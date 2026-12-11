# Contributing

Thanks for helping improve Awesome Nmap. This repository is a curated catalog, so relevance and accuracy matter more than entry count.

## What we accept

- Official Nmap documentation and high-quality learning material.
- Useful tools, libraries, parsers, integrations, reporting utilities, and datasets directly related to Nmap.
- NSE references and script collections, with clear provenance and risk context.
- Original educational guides and safe, authorized lab examples.

## What we do not accept

- Unrelated tools, link farms, SEO pages, referral links, or resources with no clear Nmap connection.
- Malicious downloads, credential theft, persistence, evasion, exploit payload collections, or instructions for unauthorized activity.
- Unverified claims about safety, maintenance, license, or vulnerability coverage.
- Copied third-party code, scripts, binaries, or data without explicit redistribution rights.
- Entries whose only purpose is to promote a commercial service without useful technical substance.

## Add a catalog entry

1. Find the appropriate file under `catalog/`.
2. Add one YAML object with a stable kebab-case `id`.
3. Use the canonical upstream URL and a concise description ending with a period.
4. Keep `verification.status: pending` and `checked_on: null` unless you checked the link and content yourself.
5. Record upstream license only when it is explicitly stated by the upstream project; otherwise use `null`.
6. Set `risk.level` and `risk.requires_authorization` conservatively for operational resources.
7. Run `make check` and inspect the generated README diff.
8. Submit a pull request explaining why the resource is useful and what you verified.

## Entry review standards

Maintainers evaluate relevance, quality, authenticity, licensing, maintenance signals, safety, duplication, and documentation accuracy. A successful HTTP response does not prove a resource is trustworthy or maintained. An `active` maintenance status requires evidence from the upstream project; otherwise use `unknown`.

## Local development

```bash
python -m venv .venv
. .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -e '.[dev]'
make check
```

Available commands (the package also installs an `anmap` alias):

```bash
awesome-nmap version
awesome-nmap validate
awesome-nmap generate
awesome-nmap generate --check
awesome-nmap list
awesome-nmap list nse --json
awesome-nmap search xml
awesome-nmap show nmap-official
awesome-nmap export --format json --output catalog.json
awesome-nmap export --format yaml
awesome-nmap duplicates
awesome-nmap audit metadata
awesome-nmap check-links --only-verified --timeout 12
```

Equivalent file-based wrappers exist under `scripts/` (for example `python scripts/validate_catalog.py`).

The link checker contacts external sites. It is not part of the default local validation suite. No command in this project executes Nmap or an NSE script.

## Pull request expectations

- Keep PRs focused and avoid unrelated catalog churn.
- Include source URLs and the basis for any verification or risk claim.
- Do not include real target details, credentials, tokens, private scan results, or sensitive network maps.
- Update `CHANGELOG.md` when a change materially affects the project or its published catalog contract.
- Follow [DEPRECATION.md](DEPRECATION.md) when proposing a removal or a status change for an existing entry.
- Be responsive to maintainer review and keep entries accurate.
