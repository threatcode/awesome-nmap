# Getting started

## Browse the catalog

The catalog is data-driven: YAML files under `catalog/` are the source of truth, validated against a JSON Schema and rendered into this site and the README.

```bash
pip install awesome-nmap-catalog
awesome-nmap list            # all entries
awesome-nmap list nse        # one category
awesome-nmap search tls      # full-text search
awesome-nmap show ssl-cert   # entry detail
awesome-nmap export --format yaml > catalog.yaml
```

The `anmap` command is an alias for `awesome-nmap`. Every command supports `--json` where useful; see the [CLI reference](cli.md).

## Install Nmap

Use the package or installer from the [official Nmap download page](https://nmap.org/download.html). Follow the operating-system-specific instructions and verify the installed version using the documented version option.

## Learn before scanning

Read the [Nmap reference guide](https://nmap.org/book/man.html) and understand host discovery, port states, service detection, timing, and output. Start in a local lab or on a machine you administer.

## Authorization first

Before any scan, confirm written authorization, target scope, allowed techniques, time window, rate limits, data handling, and emergency contacts. A network being reachable or publicly exposed is not permission to test it.

## Save structured output

For software integrations, prefer Nmap XML output and retain the original artifact securely. See [Output formats](output-formats.md).
