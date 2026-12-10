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
8. **License provenance is preserved.** The existing root NPSL license must not be silently replaced; linked projects retain their own licenses.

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

### Phase 2 — Catalog and schema
- [x] Create YAML catalog files.
- [x] Define JSON Schema.
- [x] Define stable IDs, license, risk, verification, and maintenance fields.
- [x] Add duplicate and metadata validation.
- Exit: every catalog record validates locally.

### Phase 3 — README generator
- [x] Generate category sections from YAML.
- [x] Sort entries deterministically.
- [x] Preserve static README content outside generated markers.
- [x] Add `--check` mode.
- Exit: unchanged inputs generate byte-identical README content.

### Phase 4 — Starter content
- [x] Populate official references and selected ecosystem candidates.
- [x] Mark unreviewed entries pending.
- [x] Include provenance and risk/authorization metadata.
- Exit: no placeholder or fabricated verification claims remain.

### Phase 5 — CI and tests
- [x] Add unit tests for catalog loading, validation, generation, and CLI.
- [x] Add GitHub Actions validation workflow.
- [x] Add scheduled link checking workflow.
- [x] Add dependency automation configuration.
- Exit: CI checks data and generated output without running scans.

### Phase 6 — Knowledge documentation
- [x] Write fundamentals, NSE, output, safety, and workflow guides.
- [x] Add illustrative XML and local-only examples.
- [ ] Review all examples with a maintainer and test only in a controlled lab.
- Exit: guides explain methodology and safety without implying authorization can be assumed.

### Phase 7 — Documentation website
- [ ] Decide whether a website is needed based on catalog size and contributor demand.
- [ ] If approved, build a static site from Markdown and catalog data.
- [ ] Reuse the same YAML source; do not fork content into a second database.
- [ ] Add search, category filters, and resource detail pages.
- Exit: website output is reproducible from the repository.

### Phase 8 — CLI distribution
- [x] Add local catalog CLI in the repository.
- [ ] Publish package only after package-name, release, provenance, and supply-chain review.
- [ ] Add versioned JSON export contract.
- Exit: CLI remains a catalog tool and never invokes Nmap.

### Phase 9 — Community operations
- [ ] Assign category maintainers.
- [ ] Review stale and unreachable items monthly.
- [ ] Publish release notes and a changelog.
- [ ] Establish a transparent deprecation/removal policy.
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
