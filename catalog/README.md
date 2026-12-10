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

## NSE script metadata

Entries with `type: script-reference` in the `nse` category must include an `nse` block:

```yaml
nse:
  script_name: http-title            # must equal the entry id
  upstream_categories: [default, discovery, safe]  # official NSEDoc categories
  service: http                      # optional nmap service name or null
  protocol: tcp                      # optional tcp or udp
```

`upstream_categories` records the categories published by NSEDoc. These are upstream script classifications and are deliberately kept separate from this project's `risk.level`/`requires_authorization` fields: a script in the `safe` category can still require authorization, and `default` membership does not imply harmlessness. Do not add an `nse` block to non-NSE entries.

## Risk metadata

`risk.level` describes the potential operational impact of using a resource, not the risk of visiting its website. `requires_authorization` must be true for scanning, probing, enumeration, or other network activity. High-impact categories must require authorization by schema rule.
