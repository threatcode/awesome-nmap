# Repository agent instructions

These instructions apply to coding assistants and automated contributors working in this repository.

## Project intent

Maintain a curated Nmap knowledge catalog. Do not turn this repository into a scanner, target discovery service, exploit runner, or unattended network assessment platform.

## Source of truth

- Catalog data: `catalog/*.yaml`.
- Data contract: `schemas/catalog-entry.schema.json`.
- README output: content between the generated markers in `README.md`.
- Project roadmap: `PLAN.md`; work checklist: `TODO.md`.

## Required workflow

1. Read `CONTRIBUTING.md` and `SECURITY.md` before modifying catalog content.
2. Make the smallest focused change.
3. Do not invent project status, license, version, risk, or verification data.
4. Keep pending entries pending until verified against upstream sources.
5. Run `make check` after code/catalog changes.
6. Regenerate README with `awesome-nmap generate` and commit the output.
7. Do not run Nmap, NSE scripts, or scans as part of development or CI.

## Code conventions

- Python 3.10+ with type hints.
- Use standard library features where practical; keep runtime dependencies small.
- Keep validation deterministic and offline.
- Avoid network access in unit tests.
- Use stable, descriptive IDs and deterministic sorting.
- Report actionable validation errors with file paths and entry IDs.
- `docs/catalog/` pages are generated at MkDocs build time by `hooks.py`/`awesome_nmap.docsgen`; they are gitignored and must never be edited by hand.

## Security and privacy

Never add credentials, tokens, real target inventories, private scan output, or personally identifying details. Do not add workflows that scan public targets or execute downloaded code.
