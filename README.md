# Awesome Nmap

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Validate](https://github.com/threatcode/awesome-nmap/actions/workflows/validate.yml/badge.svg)](https://github.com/threatcode/awesome-nmap/actions/workflows/validate.yml)

> A curated directory of Nmap documentation, NSE resources, companion tools, integrations, reporting utilities, and authorized network-assessment learning material.

**Awesome Nmap is a knowledge catalog, not a scanning service.** It does not execute Nmap, run NSE scripts, scan targets, or collect network data. Every operational example is intended for systems you own or are explicitly authorized to assess.

## Contents

- [What belongs here](#what-belongs-here)
- [Quick start](#quick-start)
- [Catalog](#catalog)
- [Guides and examples](#guides-and-examples)
- [Catalog maintenance](#catalog-maintenance)
- [Safety and responsible use](#safety-and-responsible-use)
- [Contributing](#contributing)
- [License and third-party rights](#license-and-third-party-rights)

## What belongs here

This project curates high-quality resources that directly improve understanding, use, integration, or analysis of [Nmap](https://nmap.org/). Entries should be useful, relevant, described accurately, and linked to their canonical upstream source. Prefer a small, reviewed catalog over an unfiltered collection.

## Quick start

Browse the sections below or use the optional catalog CLI locally:

```bash
python -m pip install -e '.[dev]'
awesome-nmap validate
awesome-nmap list tools
awesome-nmap search xml
awesome-nmap show nmap-official
```

To regenerate this README after editing catalog files:

```bash
awesome-nmap generate
```

To verify that the checked-in README matches the catalog:

```bash
awesome-nmap generate --check
```

## Catalog

<!-- BEGIN AUTO-GENERATED CATALOG -->

### Automation and workflows

- [Nmap Scripting Engine](https://nmap.org/book/nse-usage.html) — Nmap extension framework for running scripts that gather information and perform network checks. (`pending`; risk: `moderate`).
- [Nmap XML document type definition](https://svn.nmap.org/nmap/docs/nmap.dtd) — The upstream Nmap XML DTD that describes the structure of machine-readable Nmap output. (`pending`; risk: `informational`).

### Datasets and fingerprints

- [Nmap OS detection reference](https://nmap.org/book/osdetect.html) — The official documentation describing Nmap operating-system detection and fingerprint interpretation. (`pending`; risk: `informational`).
- [Nmap service and version detection reference](https://nmap.org/book/vscan.html) — The official documentation describing service probes and version detection behavior. (`pending`; risk: `informational`).

### Integrations

- [IVRE Nmap integration](https://ivre.rocks/) — IVRE documents workflows for importing and analyzing Nmap scan results in a network inventory. (`pending`; risk: `moderate`).
- [Zenmap](https://nmap.org/zenmap/) — The graphical user interface historically distributed with Nmap for building and reviewing scan profiles and results. (`pending`; risk: `moderate`).

### Learning resources

- [Awesome manifesto](https://github.com/sindresorhus/awesome/blob/main/awesome.md) — The curation principles for high-quality Awesome lists, including relevance, descriptions, and licensing. (`pending`; risk: `informational`).
- [Nmap reference guide](https://nmap.org/book/man.html) — The official Nmap reference guide describing command-line options, scan techniques, and output. (`pending`; risk: `informational`).
- [NSEDoc](https://nmap.org/book/port-scanning-techniques.html) — The official NSE script documentation index with script details, categories, and arguments. (`pending`; risk: `informational`).

### Libraries and parsers

- [libnmap](https://github.com/savon-noir/python-libnmap) — A Python library for parsing Nmap output and building related network inventory workflows. (`pending`; risk: `informational`).
- [python-nmap](https://github.com/home-assistant-libs/python-nmap) — A Python library that provides an interface for interacting with Nmap and parsing its results. (`pending`; risk: `moderate`).

### Nmap Scripting Engine (NSE)

- [http-title](https://nmap.org/nsedoc/scripts/http-title.html) — Retrieves the title of a web server default page and follows a limited number of HTTP redirects. (`verified`; risk: `low`).
- [NSE documentation](https://nmap.org/book/nse.html) — The official guide to the Nmap Scripting Engine, script execution, script arguments, and development. (`pending`; risk: `informational`).
- [NSE script categories](https://nmap.org/nsedoc/categories/) — The official definitions of Nmap NSE categories such as discovery, safe, intrusive, vuln, and default. (`pending`; risk: `informational`).
- [NSE script reference](https://nmap.org/nsedoc/) — The official searchable reference for individual Nmap Scripting Engine scripts and their metadata. (`pending`; risk: `informational`).
- [ssh-hostkey](https://nmap.org/nsedoc/scripts/ssh-hostkey.html) — Retrieves SSH host-key fingerprints and related public-key information from an SSH service. (`verified`; risk: `low`).
- [ssl-cert](https://nmap.org/nsedoc/scripts/ssl-cert.html) — Retrieves certificate metadata from an SSL/TLS service for authorized inventory and review. (`verified`; risk: `low`).

### Official resources

- [Nmap documentation](https://nmap.org/docs.html) — The official documentation index for Nmap installation, usage, reference material, and related topics. (`pending`; risk: `informational`).
- [Nmap Network Scanning book](https://nmap.org/book/) — The official online book covering Nmap discovery, port scanning, service detection, and output. (`pending`; risk: `informational`).
- [Nmap official website](https://nmap.org/) — The official home of Nmap, including downloads, documentation, news, and project information. (`pending`; risk: `informational`).
- [Nmap source repository](https://github.com/nmap/nmap) — The upstream source repository for Nmap and its maintained project files. (`pending`; risk: `informational`).

### Reporting and visualization

- [IVRE](https://github.com/ivre/ivre) — An open-source network recon framework that can store, enrich, query, and visualize scan results. (`pending`; risk: `moderate`).
- [Nmap XML output reference](https://nmap.org/book/man-output.html) — The official explanation of Nmap output formats, including XML as a machine-readable integration format. (`pending`; risk: `informational`).

### Tools

- [Masscan](https://github.com/robertdavidgraham/masscan) — A high-speed port scanner; use only with carefully scoped authorization and rate controls. (`pending`; risk: `high`).
- [Naabu](https://github.com/projectdiscovery/naabu) — A port scanning tool from ProjectDiscovery that can be used in an authorized asset-discovery workflow. (`pending`; risk: `moderate`).
- [Nmap](https://nmap.org/download.html) — A network discovery and security auditing utility used for host discovery and service inventory. (`pending`; risk: `moderate`).
- [RustScan](https://github.com/bee-san/RustScan) — A fast port scanner designed to identify open ports and hand results to Nmap for service enumeration. (`pending`; risk: `moderate`).

<sub>Verification and risk labels describe this catalog's review metadata; they are not a safety guarantee or endorsement.</sub>

<!-- END AUTO-GENERATED CATALOG -->

## Guides and examples

- [Getting started](docs/getting-started.md) — install Nmap and understand the basic workflow.
- [Nmap fundamentals](docs/fundamentals.md) — hosts, ports, services, and scan behavior.
- [NSE guide](docs/nse-guide.md) — script categories, selection, and risk considerations.
- [Output formats](docs/output-formats.md) — why XML is preferred for programmatic processing.
- [Authorized assessment workflow](docs/guides/authorized-assessment.md) — scoping, approvals, execution, and reporting.
- [Web service discovery](docs/guides/web-service-discovery.md) — controlled HTTP/TLS inventory examples.
- [XML example](examples/xml/README.md) — a minimal illustrative Nmap XML document.
- [Scan profiles](examples/profiles/README.md) — safe, opt-in local/lab examples.

## Catalog maintenance

The YAML files under `catalog/` are the source of truth. JSON Schema validates their structure; the CLI checks IDs, URLs, categories, and metadata; the README generator renders this page deterministically. Catalog entries start as `pending` until a maintainer reviews the resource and records a verification date.

See [CONTRIBUTING.md](CONTRIBUTING.md), [PLAN.md](PLAN.md), [TODO.md](TODO.md), and [APPLYING.md](APPLYING.md).

## Safety and responsible use

Only perform discovery, port enumeration, service detection, or NSE checks on systems for which you have explicit authorization. Network scans can disrupt fragile services, trigger monitoring, expose sensitive information, or violate policy and law. NSE scripts are executable code and are not sandboxed by Nmap. Review scripts and their effects before running them, and do not assume a category label makes a script harmless.

This repository does not provide a hosted scanner, target list, stealth workflow, exploit payloads, or unattended scanning automation. Read [SECURITY.md](SECURITY.md) and [docs/security.md](docs/security.md).

## Contributing

Suggestions and pull requests are welcome. Submit one resource per catalog entry, use its canonical upstream URL, include a factual description, and leave verification fields as `pending` unless you personally checked the resource. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License and third-party rights

The source repository currently carries an existing **Nmap Public Source License (NPSL) 0.95** file. This scaffold intentionally does not replace or reproduce that license. Preserve the original root `LICENSE` file when applying these changes. The NPSL applies only as defined by its terms; it should not be assumed to relicense third-party resources linked from this catalog. See [LICENSE.PRESERVE.md](LICENSE.PRESERVE.md) before publishing or changing licensing.
