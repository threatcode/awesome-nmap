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
awesome-nmap duplicates
awesome-nmap audit metadata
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

- [Nmap Scripting Engine](https://nmap.org/book/nse-usage.html) — Nmap extension framework for running scripts that gather information and perform network checks. (`verified`; risk: `moderate`).
- [Nmap XML document type definition](https://svn.nmap.org/nmap/docs/nmap.dtd) — The upstream Nmap XML DTD that describes the structure of machine-readable Nmap output. (`verified`; risk: `informational`).

### Datasets and fingerprints

- [Nmap OS detection reference](https://nmap.org/book/osdetect.html) — The official documentation describing Nmap operating-system detection and fingerprint interpretation. (`verified`; risk: `informational`).
- [Nmap service and version detection reference](https://nmap.org/book/vscan.html) — The official documentation describing service probes and version detection behavior. (`verified`; risk: `informational`).
- [Nmap service probes file format](https://nmap.org/book/vscan-fileformat.html) — Official documentation for the nmap-service-probes file that defines service and version detection probes. (`verified`; risk: `informational`).

### Integrations

- [IVRE Nmap integration](https://ivre.rocks/) — IVRE documents workflows for importing and analyzing Nmap scan results in a network inventory. (`verified`; risk: `moderate`).
- [Zenmap](https://nmap.org/zenmap/) — The graphical user interface historically distributed with Nmap for building and reviewing scan profiles and results. (`verified`; risk: `moderate`).

### Learning resources

- [Awesome manifesto](https://github.com/sindresorhus/awesome/blob/main/awesome.md) — The curation principles for high-quality Awesome lists, including relevance, descriptions, and licensing. (`verified`; risk: `informational`).
- [Hack The Box](https://www.hackthebox.com/) — Cybersecurity training platform offering controlled machines and challenges for practicing reconnaissance and enumeration. (`verified`; risk: `informational`).
- [Nmap reference guide](https://nmap.org/book/man.html) — The official Nmap reference guide describing command-line options, scan techniques, and output. (`verified`; risk: `informational`).
- [Port scanning techniques](https://nmap.org/book/man-port-scanning-techniques.html) — The official documentation describing Nmap port scanning techniques, timing, and firewall interaction. (`verified`; risk: `informational`).
- [TryHackMe](https://tryhackme.com/) — Hands-on cybersecurity training platform with guided rooms and labs covering network and web fundamentals. (`verified`; risk: `informational`).

### Libraries and parsers

- [defusedxml](https://github.com/tiran/defusedxml) — Python XML parsing helpers that restrict entity expansion and other attacks when processing untrusted XML such as scan output. (`verified`; risk: `informational`).
- [libnmap](https://github.com/savon-noir/python-libnmap) — A Python library for parsing Nmap output and building related network inventory workflows. (`verified`; risk: `informational`).
- [python-nmap](https://github.com/home-assistant-libs/python-nmap) — A Python library that provides an interface for interacting with Nmap and parsing its results. (`verified`; risk: `moderate`).
- [xmltodict](https://github.com/martinblech/xmltodict) — Python library that converts XML documents to dictionaries and back; a lightweight option for simple Nmap XML processing. (`verified`; risk: `informational`).

### Nmap Scripting Engine (NSE)

- [banner](https://nmap.org/nsedoc/scripts/banner.html) — Connects to an open TCP port and prints the service banner sent within a short timeout. (`verified`; risk: `low`).
- [dns-service-discovery](https://nmap.org/nsedoc/scripts/dns-service-discovery.html) — Uses DNS Service Discovery to enumerate services advertised by a host, typically on UDP port 5353. (`verified`; risk: `low`).
- [ftp-anon](https://nmap.org/nsedoc/scripts/ftp-anon.html) — Checks whether an FTP server permits anonymous logins and lists the root directory when it does. (`verified`; risk: `low`).
- [http-enum](https://nmap.org/nsedoc/scripts/http-enum.html) — Enumerates directories used by popular web applications using a fingerprint database; upstream categorizes it as discovery, intrusive, and vuln. (`verified`; risk: `moderate`).
- [http-headers](https://nmap.org/nsedoc/scripts/http-headers.html) — Performs a HEAD request against a web server root and displays the returned HTTP headers. (`verified`; risk: `low`).
- [http-title](https://nmap.org/nsedoc/scripts/http-title.html) — Retrieves the title of a web server default page and follows a limited number of HTTP redirects. (`verified`; risk: `low`).
- [NSE documentation](https://nmap.org/book/nse.html) — The official guide to the Nmap Scripting Engine, script execution, script arguments, and development. (`verified`; risk: `informational`).
- [NSE script categories](https://nmap.org/nsedoc/categories/) — The official definitions of Nmap NSE categories such as discovery, safe, intrusive, vuln, and default. (`verified`; risk: `informational`).
- [NSE script reference](https://nmap.org/nsedoc/) — The official searchable reference for individual Nmap Scripting Engine scripts and their metadata. (`verified`; risk: `informational`).
- [smb-os-discovery](https://nmap.org/nsedoc/scripts/smb-os-discovery.html) — Attempts to determine operating system, computer name, domain, workgroup, and system time over SMB. (`verified`; risk: `low`).
- [snmp-sysdescr](https://nmap.org/nsedoc/scripts/snmp-sysdescr.html) — Queries an SNMP service for system description and uptime information. (`verified`; risk: `low`).
- [ssh-hostkey](https://nmap.org/nsedoc/scripts/ssh-hostkey.html) — Retrieves SSH host-key fingerprints and related public-key information from an SSH service. (`verified`; risk: `low`).
- [ssh2-enum-algos](https://nmap.org/nsedoc/scripts/ssh2-enum-algos.html) — Reports the key-exchange, host-key, encryption, MAC, and compression algorithms offered by an SSH2 server. (`verified`; risk: `low`).
- [ssl-cert](https://nmap.org/nsedoc/scripts/ssl-cert.html) — Retrieves certificate metadata from an SSL/TLS service for authorized inventory and review. (`verified`; risk: `low`).
- [ssl-enum-ciphers](https://nmap.org/nsedoc/scripts/ssl-enum-ciphers.html) — Initiates repeated TLS connections to enumerate accepted cipher suites and compressors; it is noisy and categorized intrusive upstream. (`verified`; risk: `moderate`).
- [vulners](https://nmap.org/nsedoc/scripts/vulners.html) — Queries the vulners.com API for known vulnerabilities matching software versions detected during a scan; sends version data to a third-party service. (`verified`; risk: `moderate`).

### Official resources

- [Nmap documentation](https://nmap.org/docs.html) — The official documentation index for Nmap installation, usage, reference material, and related topics. (`verified`; risk: `informational`).
- [Nmap Network Scanning book](https://nmap.org/book/) — The official online book covering Nmap discovery, port scanning, service detection, and output. (`verified`; risk: `informational`).
- [Nmap official website](https://nmap.org/) — The official home of Nmap, including downloads, documentation, news, and project information. (`verified`; risk: `informational`).
- [Nmap source repository](https://github.com/nmap/nmap) — The upstream source repository for Nmap and its maintained project files. (`verified`; risk: `informational`).

### Reporting and visualization

- [Dradis Framework Community Edition](https://github.com/dradis/dradis-ce) — Collaborative reporting and issue-tracking framework used to organize penetration test findings and evidence. (`verified`; risk: `low`).
- [Faraday](https://github.com/infobyte/faraday) — Open-source vulnerability management and security-workflow platform that aggregates findings from multiple assessment tools. (`verified`; risk: `low`).
- [IVRE](https://github.com/ivre/ivre) — An open-source network recon framework that can store, enrich, query, and visualize scan results. (`verified`; risk: `moderate`).
- [Nmap XML output reference](https://nmap.org/book/man-output.html) — The official explanation of Nmap output formats, including XML as a machine-readable integration format. (`verified`; risk: `informational`).

### Tools

- [Masscan](https://github.com/robertdavidgraham/masscan) — A high-speed port scanner; use only with carefully scoped authorization and rate controls. (`verified`; risk: `high`).
- [Naabu](https://github.com/projectdiscovery/naabu) — A port scanning tool from ProjectDiscovery that can be used in an authorized asset-discovery workflow. (`verified`; risk: `moderate`).
- [Nmap](https://nmap.org/download.html) — A network discovery and security auditing utility used for host discovery and service inventory. (`verified`; risk: `moderate`).
- [Nuclei](https://github.com/projectdiscovery/nuclei) — Template-based vulnerability scanner from ProjectDiscovery for authorized security assessments. (`verified`; risk: `high`).
- [RustScan](https://github.com/bee-san/RustScan) — A fast port scanner designed to identify open ports and hand results to Nmap for service enumeration. (`verified`; risk: `moderate`).
- [sslscan](https://github.com/rbsec/sslscan) — Command-line tool that probes SSL/TLS services and reports supported protocols and cipher suites. (`verified`; risk: `moderate`).
- [testssl.sh](https://github.com/drwetter/testssl.sh) — Bash-based TLS/SSL testing tool that checks service configuration, certificates, and known vulnerabilities. (`verified`; risk: `moderate`).
- [ZMap](https://github.com/zmap/zmap) — A fast single-packet network scanner designed for large-scale surveys; use only within an explicitly authorized scope. (`verified`; risk: `high`).

<sub>Verification and risk labels describe this catalog's review metadata; they are not a safety guarantee or endorsement.</sub>

<!-- END AUTO-GENERATED CATALOG -->

## Guides and examples

- [Getting started](docs/getting-started.md) — install Nmap and understand the basic workflow.
- [Nmap fundamentals](docs/fundamentals.md) — hosts, ports, services, and scan behavior.
- [NSE guide](docs/nse-guide.md) — script categories, selection, and risk considerations.
- [Output formats](docs/output-formats.md) — why XML is preferred for programmatic processing.
- [Authorized assessment workflow](docs/guides/authorized-assessment.md) — scoping, approvals, execution, and reporting.
- [Web service discovery](docs/guides/web-service-discovery.md) — controlled HTTP/TLS inventory examples.
- [XML example](examples/xml/README.md) — synthetic Nmap XML fixtures, including `scan-sample.xml`.
- [Scan profiles](examples/profiles/README.md) — safe, opt-in local/lab examples.
- [Report examples](examples/reports/README.md) — parsed inventory JSON derived from the sample XML.
- [Documentation site](https://threatcode.github.io/awesome-nmap/) — MkDocs site with generated catalog pages.
- [CLI reference](docs/cli.md) — full command documentation for `awesome-nmap`/`anmap`.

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
