# Awesome Nmap — implementation plan

This document describes the current state and the remaining work. It does not
repeat contribution, release, or removal policies; those are linked in
[Release and operations](#release-and-operations).

## Product definition

Awesome Nmap is a GitHub-first, community-maintained knowledge catalog for Nmap. The canonical content lives in structured YAML under `catalog/`; schemas, validation, tests, and deterministic generation keep the rendered README consistent.

### In scope

- Curated links to official Nmap documentation, NSE references, companion tools, libraries, reporting utilities, integrations, datasets, and learning resources.
- Accurate resource metadata, provenance, license notes, maintenance state, and review state.
- Static documentation and authorized-use examples.
- Local catalog CLI for validation, search, show, list, export, README generation, and optional link checks.
- GitHub Actions for validation, generation checks, and scheduled link verification.

### Out of scope for this repository

- Performing scans or accepting target addresses.
- Running arbitrary NSE scripts or downloading/executing third-party scripts.
- Hosting a scanner or scan API.
- Exploit execution, credential attacks, denial-of-service testing, stealth/evasion workflows, or bulk public-target scanning.
- Copying Nmap source/data or third-party projects into this repository without license review.

## Architecture decisions

These decisions are settled; changing one requires a dedicated proposal and a changelog entry.

1. **YAML is canonical.** One resource per entry; generated Markdown is not edited by hand inside the marked block.
2. **JSON Schema is the structural contract.** `schemas/catalog-entry.schema.json` defines the entry model.
3. **Validation is deterministic and network-independent.** Normal CI never requires external websites to be available.
4. **Link checks are scheduled and advisory by default.** Network errors, rate limits, redirects, and temporary outages need manual interpretation.
5. **Verification is distinct from maintenance.** `verification.status` describes whether a maintainer checked a reference; `maintenance.status` describes upstream project activity.
6. **Risk metadata is explicit.** Operational risk and authorization requirements are documented separately from upstream NSE category tags.
7. **No scan engine.** The CLI manages catalog information only.
8. **License provenance is preserved.** The project uses MIT for its own code, docs, and catalog data; linked projects retain their own licenses and recorded upstream licenses are not assumed compatible.

## Current state

Shipped on `main`. Changes added after the `1.0.1` release are recorded under
`[Unreleased]` in `CHANGELOG.md`:

- **Catalog:** 146 entries across 9 categories in `catalog/*.yaml`, with stable IDs, canonical URLs, verification and maintenance dates, upstream and risk metadata, and optional NSE category blocks. `awesome-nmap validate` reports this count.
- **Validation and tooling:** JSON Schema contract, semantic validation, deterministic README generation with `--check`, duplicate detection, metadata audit, advisory link checking with JSON reports, and offline Nmap XML parsing.
- **CLI:** `awesome-nmap`/`anmap` with list, search, show, validate, generate, export, duplicates, audit, check-links, and version; JSON and YAML output; `scripts/` wrappers. The CLI never invokes Nmap.
- **Documentation:** MkDocs Material site generated from the same YAML, core and assessment guides, authorized-use examples, CLI reference, and generated category and per-resource pages.
- **CI and repository configuration:** validation, link-check, pip-audit, docs, Pages, and release workflows with actions pinned to commit SHAs; Dependabot; CODEOWNERS; issue and PR templates; branch protection on `main` with 5 required checks and 1 approving review; the labels used by issue templates exist.
- **Distribution:** `awesome-nmap-catalog` 1.0.1 on PyPI; `release.yml` builds and publishes distributions on `v*` tags using OIDC trusted publishing. PyPI-side trusted-publisher registration is still pending (see Blocked).
- **Governance:** `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`, `RELEASE.md`, `DEPRECATION.md`, `LICENSE`, and `LICENSE.PRESERVE.md`.

## In progress

No implementation work is mid-flight on `main`. A maintainer moves an item here from the backlog when someone claims it; otherwise it remains unscheduled below.

## Blocked

These items wait on maintainer-controlled configuration, an external decision, or a qualified reviewer, not on additional implementation work.

| Item | Owner | Target | Blocker |
| --- | --- | --- | --- |
| Register the PyPI trusted publisher for the `pypi` environment so `v*` tag pushes can publish | `@khulnasoft-bot` (default CODEOWNER) | Unscheduled | PyPI-side configuration; the workflow change is already merged. |
| Assign category maintainers and a monthly review cadence | `@khulnasoft-bot` (default CODEOWNER) | Unscheduled | Maintainer decision; tracked in [#13](https://github.com/threatcode/awesome-nmap/issues/13). |
| Review guides and examples with an Nmap-experienced maintainer; test commands only in a controlled lab | `@khulnasoft-bot` (default CODEOWNER) | Unscheduled | Requires a qualified reviewer and a controlled lab; no scans run in development or CI. |
| Choose the next release version and date, then publish release notes | `@khulnasoft-bot` (default CODEOWNER) | Unscheduled | Maintainer authorization; checklist in `RELEASE.md`. |
| Assign owners and milestones for remaining work | `@khulnasoft-bot` (default CODEOWNER) | Unscheduled | No GitHub milestones are configured; maintainers set targets during triage. |

Owners come from the default rule in `.github/CODEOWNERS` until maintainers claim items. "Unscheduled" is used instead of a target date because no milestone or committed date exists; maintainers replace it when triaging.

## Backlog

Not scheduled and not blocked. `TODO.md` holds the full checklist.

- **Catalog quality:** canonical URLs, upstream license verification, risk and authorization levels, duplicate cleanup and documented renames, and careful NSE expansion. Follow `DEPRECATION.md` for downgrades and removals.
- **Documentation:** review guides for authorization language, keep terminology accurate, and consider additional guides as demand grows.
- **Follow-up proposals:** [#10](https://github.com/threatcode/awesome-nmap/issues/10) consolidate CLI and package distribution status, [#11](https://github.com/threatcode/awesome-nmap/issues/11) executable acceptance checks, [#12](https://github.com/threatcode/awesome-nmap/issues/12) regression tests proving tooling cannot execute Nmap or NSE scripts, [#13](https://github.com/threatcode/awesome-nmap/issues/13) monthly maintenance and ownership.

## Release and operations

- **Release checklist and versioning:** `RELEASE.md`.
- **Contribution and review standards:** `CONTRIBUTING.md`.
- **Deprecation, status downgrades, and removals:** `DEPRECATION.md`.
- **Current checklist:** `TODO.md`.
- **Local verification:** `make check` (data sync, validate, `generate --check`, pytest, ruff) and `make docs` (`mkdocs build --strict`).

## Definition of done

- `awesome-nmap validate` passes.
- `awesome-nmap generate --check` passes.
- `pytest` passes.
- Ruff passes.
- Every catalog entry has a stable unique ID, canonical URL, concise description, category, type, and review state.
- No CI workflow executes Nmap or third-party NSE scripts.
- README generated block matches catalog data.
- Root license preservation instructions are followed.
