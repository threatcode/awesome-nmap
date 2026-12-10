# Catalog format and categories

The YAML files in this directory are the canonical data source. Each list item is one resource and must validate against `schemas/catalog-entry.schema.json`.

| File | Category | Contents |
|---|---|---|
| `official.yaml` | `official` | Nmap-owned official resources. |
| `nse-scripts.yaml` | `nse` | NSE documentation and script indexes. |
| `tools.yaml` | `tools` | Nmap and related command-line tools. |
| `libraries.yaml` | `libraries` | Language bindings and parsers. |
| `automation.yaml` | `automation` | Automation and machine-readable workflow references. |
| `reporting.yaml` | `reporting` | Inventory, output processing, and visualization. |
| `integrations.yaml` | `integrations` | GUIs and external integrations. |
| `datasets.yaml` | `datasets` | Reference data and fingerprinting material. |
| `learning.yaml` | `learning` | Books, manuals, guides, and curation resources. |

## Verification lifecycle

- `pending`: not reviewed by this project's maintainers.
- `verified`: maintainer checked the URL and content; `checked_on` must be set.
- `manual_review`: automated checking was inconclusive or content requires human review.
- `unreachable`: a maintainer confirmed the resource cannot currently be reached.
- `archived`: upstream explicitly marks the resource as archived or discontinued.

A URL being reachable does not make an entry trusted. `maintenance.status` is independent and uses `active`, `maintenance`, `archived`, or `unknown`.

## Risk metadata

`risk.level` describes the potential operational impact of using a resource, not the risk of visiting its website. `requires_authorization` must be true for scanning, probing, enumeration, or other network activity. High-impact categories must require authorization by schema rule.
