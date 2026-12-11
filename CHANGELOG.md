# Changelog

All notable changes to this project are documented here. This project follows a lightweight Keep a Changelog style; releases use Semantic Versioning where applicable.

## [Unreleased]

### Added
- `DEPRECATION.md`: a transparent policy for downgrading, deprecating, and
  removing catalog entries, using the existing verification and maintenance
  statuses and requiring evidence, review, and a changelog record.
- Eight verified catalog entries (2026-12-11): automation frameworks
  AutoRecon, Osmedeus, and ReconFTW; reporting platform DefectDojo; and
  security-platform integrations Wazuh, MISP, Shuffle SOAR, and Cortex.
  Catalog now has 146 entries.
- Six new assessment guides under `docs/guides/`: network discovery, port
  enumeration, service detection, operating-system detection, TLS
  assessment, and DNS assessment — each with scope, prerequisites,
  authorized-use requirements, lab examples (RFC 5737/doc ranges),
  limitations, and related catalog resources.
- Documentation improvements: getting-started now documents installing the
  package from PyPI and browsing the catalog via the CLI; fundamentals
  links into the new guides; output-formats documents the
  `awesome_nmap.nmapxml` parser API (verified against the test fixture);
  security links the authorized-assessment guide; FAQ updated to reflect
  that all entries are now verified; index lists the guide set.

### Changed
- `PLAN.md` reorganized into current state, in-progress, blocked, backlog, and
  release/operations sections. Completed implementation history and duplicated
  phases were removed; architecture decisions and the definition of done are
  unchanged. Remaining work records the default CODEOWNER and an unscheduled
  target instead of invented dates.
- PyPI publishing now uses OIDC trusted publishing instead of the long-lived
  `PYPI_API_TOKEN` secret. The publish job requests `id-token: write` and the
  `pypa/gh-action-pypi-publish` step no longer passes a password. Publishing
  requires a trusted publisher registered on PyPI for the `pypi` environment.

## [1.0.1] - 2026-12-11

### Fixed
- The 1.0.0 wheel did not include catalog data or the JSON schema, so the
  installed CLI could not load the catalog, and `awesome-nmap version`
  reported a stale 0.1.0. Catalog YAML and the schema now ship as package
  data under `src/awesome_nmap/data/`, synced from the contributor-facing
  `catalog/` and `schemas/` directories by `scripts/sync_data.py`
  (`make sync-data`; `make check` verifies they are in sync). The CLI
  version is now read from package metadata.

## [1.0.0] - 2026-12-11

### Added
- Initial structured catalog and schema.
- Python catalog CLI, validation, README generation, and optional link checker.
- Documentation, authorized-use examples, tests, and GitHub Actions workflows.
- Optional `nse` metadata block in the catalog schema recording official NSEDoc
  upstream categories, service, and protocol for script references.
- Ten additional verified NSE script references (banner, ftp-anon,
  ssh2-enum-algos, ssl-enum-ciphers, http-headers, http-enum, snmp-sysdescr,
  smb-os-discovery, dns-service-discovery, vulners) with upstream category
  metadata checked against NSEDoc on 2026-12-11.
- `http-lfi` was evaluated for inclusion but has no NSEDoc page (404) and was
  excluded; `http-robots.txt` was excluded because its dotted script name does
  not fit the catalog ID pattern.
- Thirty-six additional NSE script references verified against NSEDoc on
  2026-12-11 (http-methods, http-git, http-sitemap-generator,
  http-apache-server-status, sslv2, ssl-dh-params, ssl-heartbleed,
  ssh-auth-methods, sshv1, smb-enum-shares, smb-enum-users, smb-vuln-ms17-010,
  dns-zone-transfer, dns-recursion, broadcast-dhcp-discover,
  broadcast-netbios-master-browser, vnc-info, ike-version, ntp-monlist,
  ntp-info, ftp-bounce, mysql-info, mysql-empty-password, telnet-brute,
  smb2-security-mode, http-passwd, http-csrf, krb5-enum-users, redis-info,
  mongodb-info, sip-methods, ldap-search, ms-sql-info,
  http-vuln-cve2017-5638, http-stored-xss, http-sql-injection) with upstream
  categories, service, protocol, and risk level recorded.
- New verified catalog entries: ZMap, Nuclei, sslscan, testssl.sh, xmltodict,
  defusedxml, Dradis CE, Faraday, the Nmap service-probes file-format reference,
  TryHackMe, and Hack The Box.
- Fifty-four additional verified catalog entries checked on 2026-12-11:
  25 tools (ZGrab2, Amass, Subfinder, httpx, Katana, dnsx, Shuffledns, tlsx,
  asnmap, uncover, arp-scan, Massdns, DNSRecon, Enum4linux-ng, ike-scan,
  hping3, Nikto, WPScan, OWASP ZAP, theHarvester, SpiderFoot, gowitness,
  Wapiti, EyeWitness, and sqlmap at high risk), Nping and Ncrack under
  official, 10 libraries (Scapy, Impacket, dnspython, Paramiko, Netmiko,
  PySNMP, SSLyze, ncclient, NAPALM, Netaddr), 11 datasets/collections
  (SecLists, PayloadsAllTheThings, nuclei-templates, MITRE ATT&CK STIX,
  Sigma, GTFOBins, LOLBAS, Atomic Red Team, Exploit-DB, CISA KEV, FIRST
  EPSS), and 6 learning resources (PortSwigger Academy, OverTheWire Bandit,
  Root-Me, OWASP WSTG, an Nmap cheat sheet, HackTricks). Catalog now has
  138 entries.
- `awesome_nmap.duplicates` duplicate detection (IDs, normalized URLs,
  repositories, names) and `awesome-nmap duplicates` command.
- `awesome_nmap.audit` metadata audit reports and `awesome-nmap audit metadata`.
- `awesome_nmap.nmapxml`, an offline Nmap XML parser producing host/service
  inventories, with synthetic fixtures and tests.
- `awesome-nmap export --format yaml`, `--json` output for `list`/`search`,
  `version`, `duplicates`, and `audit` commands; `anmap` console-script alias.
- `scripts/` wrapper entry points for common CLI commands.
- MkDocs catalog site generation via `hooks.py` and `awesome_nmap.docsgen`:
  category pages and per-resource detail pages built from the same YAML.
- `docs/cli.md` CLI reference, `examples/xml/scan-sample.xml`, and
  `examples/reports/inventory.json`.
- Added a root `LICENSE` file under the MIT License covering project code,
  documentation, and catalog data; third-party resources remain under their
  own upstream licenses. `LICENSE.PRESERVE.md` was rewritten as contributor
  guidance for upstream content, and `APPLYING.md`, `README.md`, `PLAN.md`,
  `TODO.md`, and `RELEASE.md` updated to reflect the decision.
- Added `.github/workflows/release.yml`: pushing a `v*` tag builds the
  distributions, runs `twine check`, and publishes to PyPI using the
  `PYPI_API_TOKEN` repository secret. All actions pinned to commit SHAs.
- GitHub Actions pinned to commit SHAs, a pip-audit dependency workflow, and
  `.github/CODEOWNERS`.

### Changed
- GitHub Actions workflows now pin third-party actions to immutable commit SHAs.
- Validate workflow additionally runs duplicate detection and an export smoke check.
- All 48 catalog entries verified against upstream sources on 2026-12-11;
  upstream licenses recorded where confirmed via GitHub API or official pages
  (GPL-3.0 for python-nmap and RustScan, MIT for naabu, AGPL-3.0 for masscan,
  NPSL 0.95 for the Nmap source repo, CC0-1.0 for sindresorhus/awesome).
- Fixed a broken URL: `nmap-port-scanning-techniques` now points to
  `nmap.org/book/man-port-scanning-techniques.html` (the old
  `port-scanning-techniques.html` path returned 404).

### Notes
- Catalog entries verified as of 2026-12-11; upstream licenses remain `null`
  where verification was not possible (e.g. proprietary training platforms).
- The project license is MIT; it does not relicense or imply compatibility
  with any linked third-party resource.
