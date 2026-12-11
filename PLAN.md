# Awesome Nmap — implementation plan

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

1. **YAML is canonical.** One resource per entry; generated Markdown is not edited by hand inside the marked block.
2. **JSON Schema is the structural contract.** `schemas/catalog-entry.schema.json` defines the entry model.
3. **Validation is deterministic and network-independent.** Normal CI never requires external websites to be available.
4. **Link checks are scheduled and advisory by default.** Network errors, rate limits, redirects, and temporary outages need manual interpretation.
5. **Verification is distinct from maintenance.** `verification.status` describes whether a maintainer checked a reference; `maintenance.status` describes upstream project activity.
6. **Risk metadata is explicit.** Operational risk and authorization requirements are documented separately from upstream NSE category tags.
7. **No scan engine.** The CLI manages catalog information only.
8. **License provenance is preserved.** The project uses MIT for its own code, docs, and catalog data; linked projects retain their own licenses and recorded upstream licenses are not assumed compatible.

## Phases and exit criteria

### Phase 0 — Repository foundation
- [x] Add project overview and repository conventions.
- [x] Add governance, security, contribution, and support docs.
- [x] Add GitHub issue and PR templates.
- [x] Preserve existing license through an explicit migration note.
- Exit: project scope and contribution expectations are clear.

### Phase 1 — Taxonomy and research
- [x] Define catalog categories and allowed types.
- [x] Add official Nmap/NSE references.
- [x] Add starter ecosystem links marked pending verification.
- Exit: entries have stable categories and canonical links.

### Phase 2 — NSE catalog
- [x] Add optional `nse` metadata block to the catalog schema (script name, official upstream categories, service, protocol).
- [x] Record verified NSEDoc categories for 13 script references.
- [x] Keep upstream NSE categories separate from project risk/authorization fields.
- [x] Enforce `nse` block requirements for `script-reference` entries in validation.
- Exit: every NSE script reference carries upstream category metadata.

### Phase 3 — Catalog population
- [x] Expand catalog to 48 entries across 9 categories.
- [x] Add verified tools (ZMap, Nuclei, sslscan, testssl.sh), libraries (xmltodict, defusedxml), reporting frameworks (Dradis CE, Faraday), a dataset reference, and learning platforms.
- [x] Verify GitHub-hosted entries against the GitHub API (existence, license, activity) on 2026-12-11.
- [x] Keep unverified entries `pending`; do not invent resources to fill quotas.
- Exit: entries have stable categories, canonical links, and honest verification states.

### Phase 4 — Catalog automation
- [x] Schema + semantic validation (`awesome-nmap validate`).
- [x] Deterministic README generation with `--check` (`awesome-nmap generate`).
- [x] Duplicate detection across IDs, normalized URLs, repositories, and names (`awesome-nmap duplicates`).
- [x] External link checking with retries, timeouts, concurrency, and JSON reports (`awesome-nmap check-links`).
- [x] Metadata audit reports (`awesome-nmap audit metadata`).
- [x] Offline Nmap XML parsing (`awesome_nmap.nmapxml`) with fixtures and tests.
- Exit: catalog maintenance is deterministic, offline-first, and network checks are advisory.

### Phase 5 — CLI
- [x] Catalog CLI (`awesome-nmap`, alias `anmap`) with list/search/show/validate/generate/export/duplicates/audit/check-links/version.
- [x] JSON output for list/search/audit/duplicates; YAML export.
- [x] `scripts/` wrapper entry points.
- [ ] Publish package only after package-name, release, provenance, and supply-chain review.
- Exit: CLI remains a catalog tool and never invokes Nmap.

### Phase 6 — README generator
- [x] Generate category sections from YAML.
- [x] Sort entries deterministically.
- [x] Preserve static README content outside generated markers.
- [x] Add `--check` mode.
- Exit: unchanged inputs generate byte-identical README content.

### Phase 7 — CI and tests
- [x] Add unit tests for catalog loading, validation, generation, CLI, duplicates, audit, docsgen, and XML parsing.
- [x] Add GitHub Actions validation workflow with actions pinned to commit SHAs.
- [x] Add scheduled link checking workflow and a pip-audit dependency workflow.
- [x] Add dependency automation configuration (Dependabot) and CODEOWNERS.
- Exit: CI checks data and generated output without running scans.

### Phase 8 — Knowledge documentation
- [x] Write fundamentals, NSE, output, safety, and workflow guides.
- [x] Add illustrative XML and local-only examples.
- [ ] Review all examples with a maintainer and test only in a controlled lab.
- Exit: guides explain methodology and safety without implying authorization can be assumed.

### Phase 9 — Documentation website
- [x] Build a MkDocs Material site reusing the same YAML source (no forked content).
- [x] Generate category pages and per-resource detail pages at build time via `hooks.py`/`awesome_nmap.docsgen`.
- [x] Search via the built-in MkDocs search plugin; category navigation in the generated nav.
- [ ] Enable GitHub Pages deployment in repository settings (requires maintainer action).
- Exit: `mkdocs build --strict` reproduces the site from the repository.

### Phase 10 — CLI distribution
- [x] Add local catalog CLI in the repository (`awesome-nmap`/`anmap` entry points).
- [x] Export contract: deterministic JSON and YAML via `awesome-nmap export`.
- [ ] Publish package only after package-name, release, provenance, and supply-chain review.
- Exit: CLI remains a catalog tool and never invokes Nmap.

### Phase 11 — Community operations
- [x] Add `.github/CODEOWNERS`.
- [ ] Assign category maintainers.
- [ ] Review stale and unreachable items monthly.
- [ ] Publish release notes and a changelog (`RELEASE.md` checklist added).
- [x] Establish a transparent deprecation/removal policy (`DEPRECATION.md`).
- Exit: catalog health can be maintained by multiple contributors.

## Definition of done

- `awesome-nmap validate` passes.
- `awesome-nmap generate --check` passes.
- `pytest` passes.
- Ruff passes.
- Every catalog entry has a stable unique ID, canonical URL, concise description, category, type, and review state.
- No CI workflow executes Nmap or third-party NSE scripts.
- README generated block matches catalog data.
- Root license preservation instructions are followed.
