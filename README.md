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

- [AutoRecon](https://github.com/AutoRecon/AutoRecon) — An automated network reconnaissance framework that orchestrates Nmap and companion tools to produce structured assessment reports. (`verified`; risk: `moderate`).
- [Nmap Scripting Engine](https://nmap.org/book/nse-usage.html) — Nmap extension framework for running scripts that gather information and perform network checks. (`verified`; risk: `moderate`).
- [Nmap XML document type definition](https://svn.nmap.org/nmap/docs/nmap.dtd) — The upstream Nmap XML DTD that describes the structure of machine-readable Nmap output. (`verified`; risk: `informational`).
- [Osmedeus](https://github.com/j3ssie/osmedeus) — An automated reconnaissance workflow engine that chains scanning and enumeration tools for attack-surface discovery. (`verified`; risk: `moderate`).
- [ReconFTW](https://github.com/six2dez/reconftw) — An automated reconnaissance script that chains multiple scanning tools into a single repeatable workflow. (`verified`; risk: `moderate`).

### Datasets and fingerprints

- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) — A library of small, portable tests mapped to MITRE ATT&CK techniques for validating security controls. (`verified`; risk: `informational`).
- [CISA Known Exploited Vulnerabilities](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — The CISA catalog of vulnerabilities known to be actively exploited, useful for prioritizing remediation. (`verified`; risk: `informational`).
- [Exploit-DB](https://exploit-db.com/) — A public archive of exploits and vulnerable software for security research and authorized penetration testing. (`verified`; risk: `moderate`).
- [FIRST EPSS](https://www.first.org/epss/) — The Exploit Prediction Scoring System by FIRST, providing probabilistic scores that a CVE will be exploited in the wild. (`verified`; risk: `informational`).
- [GTFOBins](https://gtfobins.github.io/) — A curated list of Unix binaries that can be used to bypass local security restrictions in authorized assessments. (`verified`; risk: `informational`).
- [LOLBAS](https://lolbas-project.github.io/) — A catalog of living-off-the-land binaries, scripts, and libraries on Windows used for authorized security testing. (`verified`; risk: `informational`).
- [MITRE ATT&CK](https://github.com/mitre-attack/attack-stix-data) — The MITRE ATT&CK knowledge base of adversary tactics and techniques, distributed as STIX data. (`verified`; risk: `informational`).
- [Nmap OS detection reference](https://nmap.org/book/osdetect.html) — The official documentation describing Nmap operating-system detection and fingerprint interpretation. (`verified`; risk: `informational`).
- [Nmap service and version detection reference](https://nmap.org/book/vscan.html) — The official documentation describing service probes and version detection behavior. (`verified`; risk: `informational`).
- [Nmap service probes file format](https://nmap.org/book/vscan-fileformat.html) — Official documentation for the nmap-service-probes file that defines service and version detection probes. (`verified`; risk: `informational`).
- [Nuclei Templates](https://github.com/projectdiscovery/nuclei-templates) — The official, continuously updated template repository for the Nuclei vulnerability scanner. (`verified`; risk: `informational`).
- [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) — A community-driven repository of useful payloads, bypass techniques, and cheat sheets for web application security testing. (`verified`; risk: `informational`).
- [SecLists](https://github.com/danielmiessler/SecLists) — A large collection of security-related wordlists, fuzzing payloads, usernames, and directory listings for authorized testing. (`verified`; risk: `informational`).
- [Sigma](https://github.com/SigmaHQ/sigma) — A generic, open signature format for describing log events used in detection engineering and SIEM rules. (`verified`; risk: `informational`).

### Integrations

- [Cortex](https://github.com/TheHive-Project/Cortex) — An analysis engine that executes analyzers on observables to support the Cortex/TheHive security-operations ecosystem. (`verified`; risk: `low`).
- [IVRE Nmap integration](https://ivre.rocks/) — IVRE documents workflows for importing and analyzing Nmap scan results in a network inventory. (`verified`; risk: `moderate`).
- [MISP](https://github.com/MISP/MISP) — An open-source threat intelligence platform for sharing, storing, and correlating indicators of compromise. (`verified`; risk: `low`).
- [Shuffle SOAR](https://github.com/Shuffle/Shuffle) — An open-source SOAR platform for orchestrating security automation, response workflows, and third-party integrations. (`verified`; risk: `low`).
- [Wazuh](https://github.com/wazuh/wazuh) — An open-source XDR and SIEM platform for endpoint and cloud security monitoring, log analysis, and incident response. (`verified`; risk: `low`).
- [Zenmap](https://nmap.org/zenmap/) — The graphical user interface historically distributed with Nmap for building and reviewing scan profiles and results. (`verified`; risk: `moderate`).

### Learning resources

- [Awesome manifesto](https://github.com/sindresorhus/awesome/blob/main/awesome.md) — The curation principles for high-quality Awesome lists, including relevance, descriptions, and licensing. (`verified`; risk: `informational`).
- [Hack The Box](https://www.hackthebox.com/) — Cybersecurity training platform offering controlled machines and challenges for practicing reconnaissance and enumeration. (`verified`; risk: `informational`).
- [HackTricks](https://hacktricks.wiki/) — A collaborative knowledge base of penetration testing techniques, tools, and methodologies. (`verified`; risk: `informational`).
- [Nmap Cheat Sheet](https://stationx.net/nmap-cheat-sheet/) — A practical reference of common Nmap commands, flags, and scanning workflows maintained by StationX. (`verified`; risk: `informational`).
- [Nmap reference guide](https://nmap.org/book/man.html) — The official Nmap reference guide describing command-line options, scan techniques, and output. (`verified`; risk: `informational`).
- [OverTheWire Bandit](https://overthewire.org/wargames/bandit/) — A wargame that teaches Linux command-line and security fundamentals through progressive challenges. (`verified`; risk: `informational`).
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) — The OWASP guide describing a framework and test cases for web application security testing. (`verified`; risk: `informational`).
- [Port scanning techniques](https://nmap.org/book/man-port-scanning-techniques.html) — The official documentation describing Nmap port scanning techniques, timing, and firewall interaction. (`verified`; risk: `informational`).
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) — Free, hands-on web security training labs maintained by PortSwigger covering vulnerability classes and exploitation concepts. (`verified`; risk: `informational`).
- [Root-Me](https://www.root-me.org/) — A community platform of cybersecurity challenges covering network, web, crypto, and programming topics. (`verified`; risk: `informational`).
- [TryHackMe](https://tryhackme.com/) — Hands-on cybersecurity training platform with guided rooms and labs covering network and web fundamentals. (`verified`; risk: `informational`).

### Libraries and parsers

- [defusedxml](https://github.com/tiran/defusedxml) — Python XML parsing helpers that restrict entity expansion and other attacks when processing untrusted XML such as scan output. (`verified`; risk: `informational`).
- [dnspython](https://github.com/rthalley/dnspython) — A comprehensive DNS toolkit for Python supporting queries, zone transfers, dynamic updates, and name resolution. (`verified`; risk: `informational`).
- [Impacket](https://github.com/fortra/impacket) — A Python library for working with network protocols, widely used for authorized Windows protocol analysis and security research. (`verified`; risk: `moderate`).
- [libnmap](https://github.com/savon-noir/python-libnmap) — A Python library for parsing Nmap output and building related network inventory workflows. (`verified`; risk: `informational`).
- [NAPALM](https://github.com/napalm-automation/napalm) — An API that provides a normalized, multi-vendor network device configuration model for automation. (`verified`; risk: `moderate`).
- [ncclient](https://github.com/ncclient/ncclient) — A Python library for interacting with network devices via NETCONF/RESTCONF. (`verified`; risk: `moderate`).
- [Netaddr](https://github.com/netaddr/netaddr) — A Python library for manipulating and performing network address calculations on IP addresses, subnets, and ranges. (`verified`; risk: `informational`).
- [Netmiko](https://github.com/ktbyers/netmiko) — A Python library that simplifies SSH connections to network devices for automation workflows. (`verified`; risk: `moderate`).
- [Paramiko](https://github.com/paramiko/paramiko) — A Python implementation of SSHv2 for secure connections, SFTP, and command execution. (`verified`; risk: `moderate`).
- [PySNMP](https://github.com/lextudio/pysnmp) — A Python library for SNMP operations across SNMPv1/v2c/v3, maintained in the lextudio fork. (`verified`; risk: `moderate`).
- [python-nmap](https://github.com/home-assistant-libs/python-nmap) — A Python library that provides an interface for interacting with Nmap and parsing its results. (`verified`; risk: `moderate`).
- [Scapy](https://github.com/secdev/scapy) — A powerful Python packet-manipulation library for crafting, sniffing, and dissecting network packets. (`verified`; risk: `moderate`).
- [SSLyze](https://github.com/nabla-c0d3/sslyze) — A fast and thorough Python TLS/SSL scanning library for testing cipher suites, certificates, and known TLS vulnerabilities. (`verified`; risk: `moderate`).
- [xmltodict](https://github.com/martinblech/xmltodict) — Python library that converts XML documents to dictionaries and back; a lightweight option for simple Nmap XML processing. (`verified`; risk: `informational`).

### Nmap Scripting Engine (NSE)

- [banner](https://nmap.org/nsedoc/scripts/banner.html) — Connects to an open TCP port and prints the service banner sent within a short timeout. (`verified`; risk: `low`).
- [broadcast-dhcp-discover](https://nmap.org/nsedoc/scripts/broadcast-dhcp-discover.html) — Broadcasts a DHCP discover request and reports responding servers; uses a static MAC address by default to avoid address-pool exhaustion. (`verified`; risk: `low`).
- [broadcast-netbios-master-browser](https://nmap.org/nsedoc/scripts/broadcast-netbios-master-browser.html) — Discovers NetBIOS master browsers and the domains they manage via broadcast traffic. (`verified`; risk: `low`).
- [dns-recursion](https://nmap.org/nsedoc/scripts/dns-recursion.html) — Checks whether a DNS server permits recursive queries for third-party names. (`verified`; risk: `low`).
- [dns-service-discovery](https://nmap.org/nsedoc/scripts/dns-service-discovery.html) — Uses DNS Service Discovery to enumerate services advertised by a host, typically on UDP port 5353. (`verified`; risk: `low`).
- [dns-zone-transfer](https://nmap.org/nsedoc/scripts/dns-zone-transfer.html) — Attempts a DNS zone transfer (AXFR) against a nameserver; categorized intrusive upstream. (`verified`; risk: `moderate`).
- [ftp-anon](https://nmap.org/nsedoc/scripts/ftp-anon.html) — Checks whether an FTP server permits anonymous logins and lists the root directory when it does. (`verified`; risk: `low`).
- [ftp-bounce](https://nmap.org/nsedoc/scripts/ftp-bounce.html) — Checks whether an FTP server permits the PORT bounce method for proxying connections. (`verified`; risk: `low`).
- [http-apache-server-status](https://nmap.org/nsedoc/scripts/http-apache-server-status.html) — Retrieves the Apache mod_status server-status page when it is exposed and parses uptime, version, and recent requests. (`verified`; risk: `low`).
- [http-csrf](https://nmap.org/nsedoc/scripts/http-csrf.html) — Detects Cross-Site Request Forgery vulnerabilities in web applications; categorized intrusive, exploit, and vuln upstream. (`verified`; risk: `high`).
- [http-enum](https://nmap.org/nsedoc/scripts/http-enum.html) — Enumerates directories used by popular web applications using a fingerprint database; upstream categorizes it as discovery, intrusive, and vuln. (`verified`; risk: `moderate`).
- [http-git](https://nmap.org/nsedoc/scripts/http-git.html) — Checks for an exposed Git repository under the web document root and retrieves repository metadata such as remotes, the last commit, and the description. (`verified`; risk: `moderate`).
- [http-headers](https://nmap.org/nsedoc/scripts/http-headers.html) — Performs a HEAD request against a web server root and displays the returned HTTP headers. (`verified`; risk: `low`).
- [http-methods](https://nmap.org/nsedoc/scripts/http-methods.html) — Sends an OPTIONS request and tests individual HTTP methods to report which methods a web server supports, flagging potentially risky ones. (`verified`; risk: `low`).
- [http-passwd](https://nmap.org/nsedoc/scripts/http-passwd.html) — Tests for directory traversal by attempting to retrieve /etc/passwd or boot.ini; categorized intrusive and vuln upstream. (`verified`; risk: `moderate`).
- [http-sitemap-generator](https://nmap.org/nsedoc/scripts/http-sitemap-generator.html) — Spiders a web server and displays its directory structure along with file counts and types per folder; categorized intrusive upstream. (`verified`; risk: `moderate`).
- [http-sql-injection](https://nmap.org/nsedoc/scripts/http-sql-injection.html) — Spiders an HTTP server for URLs and form fields vulnerable to SQL injection; categorized intrusive and vuln upstream. (`verified`; risk: `moderate`).
- [http-stored-xss](https://nmap.org/nsedoc/scripts/http-stored-xss.html) — Probes for stored cross-site scripting conditions in web applications; categorized intrusive, exploit, and vuln upstream. (`verified`; risk: `high`).
- [http-title](https://nmap.org/nsedoc/scripts/http-title.html) — Retrieves the title of a web server default page and follows a limited number of HTTP redirects. (`verified`; risk: `low`).
- [http-vuln-cve2017-5638](https://nmap.org/nsedoc/scripts/http-vuln-cve2017-5638.html) — Detects the Apache Struts Remote Code Execution vulnerability CVE-2017-5638 at a specified URL; categorized vuln upstream. (`verified`; risk: `moderate`).
- [ike-version](https://nmap.org/nsedoc/scripts/ike-version.html) — Obtains vendor and device information from an IKE service using Main and Aggressive mode probes. (`verified`; risk: `low`).
- [krb5-enum-users](https://nmap.org/nsedoc/scripts/krb5-enum-users.html) — Discovers valid Kerberos usernames by observing KDC error responses to guessed principals. (`verified`; risk: `moderate`).
- [ldap-search](https://nmap.org/nsedoc/scripts/ldap-search.html) — Performs an LDAP search and returns the matching entries. (`verified`; risk: `low`).
- [mongodb-info](https://nmap.org/nsedoc/scripts/mongodb-info.html) — Retrieves build info and server status from a MongoDB instance. (`verified`; risk: `low`).
- [ms-sql-info](https://nmap.org/nsedoc/scripts/ms-sql-info.html) — Determines configuration and version information for Microsoft SQL Server instances. (`verified`; risk: `low`).
- [mysql-empty-password](https://nmap.org/nsedoc/scripts/mysql-empty-password.html) — Checks for MySQL accounts (root or anonymous) with empty passwords; categorized intrusive and auth upstream. (`verified`; risk: `moderate`).
- [mysql-info](https://nmap.org/nsedoc/scripts/mysql-info.html) — Connects to MySQL and reports protocol and version numbers, thread ID, status, capabilities, and the password salt. (`verified`; risk: `low`).
- [NSE documentation](https://nmap.org/book/nse.html) — The official guide to the Nmap Scripting Engine, script execution, script arguments, and development. (`verified`; risk: `informational`).
- [NSE script categories](https://nmap.org/nsedoc/categories/) — The official definitions of Nmap NSE categories such as discovery, safe, intrusive, vuln, and default. (`verified`; risk: `informational`).
- [NSE script reference](https://nmap.org/nsedoc/) — The official searchable reference for individual Nmap Scripting Engine scripts and their metadata. (`verified`; risk: `informational`).
- [ntp-info](https://nmap.org/nsedoc/scripts/ntp-info.html) — Queries an NTP server for the time and configuration variables. (`verified`; risk: `low`).
- [ntp-monlist](https://nmap.org/nsedoc/scripts/ntp-monlist.html) — Retrieves an NTP server's monitor list; categorized intrusive upstream. (`verified`; risk: `moderate`).
- [redis-info](https://nmap.org/nsedoc/scripts/redis-info.html) — Retrieves version and configuration information from a Redis server. (`verified`; risk: `low`).
- [sip-methods](https://nmap.org/nsedoc/scripts/sip-methods.html) — Enumerates the SIP methods supported by a SIP server. (`verified`; risk: `low`).
- [smb-enum-shares](https://nmap.org/nsedoc/scripts/smb-enum-shares.html) — Enumerates SMB shares and retrieves details via srvsvc MSRPC functions, falling back to common share names when access is denied; categorized intrusive upstream. (`verified`; risk: `moderate`).
- [smb-enum-users](https://nmap.org/nsedoc/scripts/smb-enum-users.html) — Enumerates user accounts on a remote Windows system over MSRPC for authorized account review; categorized intrusive upstream. (`verified`; risk: `moderate`).
- [smb-os-discovery](https://nmap.org/nsedoc/scripts/smb-os-discovery.html) — Attempts to determine operating system, computer name, domain, workgroup, and system time over SMB. (`verified`; risk: `low`).
- [smb-vuln-ms17-010](https://nmap.org/nsedoc/scripts/smb-vuln-ms17-010.html) — Detects Microsoft SMBv1 servers vulnerable to remote code execution (EternalBlue, CVE-2017-0144); categorized vuln upstream. (`verified`; risk: `moderate`).
- [smb2-security-mode](https://nmap.org/nsedoc/scripts/smb2-security-mode.html) — Reports SMBv2 message-signing configuration across supported dialects. (`verified`; risk: `low`).
- [snmp-sysdescr](https://nmap.org/nsedoc/scripts/snmp-sysdescr.html) — Queries an SNMP service for system description and uptime information. (`verified`; risk: `low`).
- [ssh-auth-methods](https://nmap.org/nsedoc/scripts/ssh-auth-methods.html) — Reports the authentication methods supported by an SSH server. (`verified`; risk: `moderate`).
- [ssh-hostkey](https://nmap.org/nsedoc/scripts/ssh-hostkey.html) — Retrieves SSH host-key fingerprints and related public-key information from an SSH service. (`verified`; risk: `low`).
- [ssh2-enum-algos](https://nmap.org/nsedoc/scripts/ssh2-enum-algos.html) — Reports the key-exchange, host-key, encryption, MAC, and compression algorithms offered by an SSH2 server. (`verified`; risk: `low`).
- [sshv1](https://nmap.org/nsedoc/scripts/sshv1.html) — Checks whether an SSH server supports the obsolete and less secure SSH protocol version 1. (`verified`; risk: `low`).
- [ssl-cert](https://nmap.org/nsedoc/scripts/ssl-cert.html) — Retrieves certificate metadata from an SSL/TLS service for authorized inventory and review. (`verified`; risk: `low`).
- [ssl-dh-params](https://nmap.org/nsedoc/scripts/ssl-dh-params.html) — Detects weak ephemeral Diffie-Hellman parameters on SSL/TLS services; categorized vuln upstream. (`verified`; risk: `moderate`).
- [ssl-enum-ciphers](https://nmap.org/nsedoc/scripts/ssl-enum-ciphers.html) — Initiates repeated TLS connections to enumerate accepted cipher suites and compressors; it is noisy and categorized intrusive upstream. (`verified`; risk: `moderate`).
- [ssl-heartbleed](https://nmap.org/nsedoc/scripts/ssl-heartbleed.html) — Detects servers vulnerable to the OpenSSL Heartbleed bug (CVE-2014-0160). (`verified`; risk: `moderate`).
- [sslv2](https://nmap.org/nsedoc/scripts/sslv2.html) — Determines whether a server supports the obsolete and less secure SSLv2 protocol and which ciphers it accepts. (`verified`; risk: `low`).
- [telnet-brute](https://nmap.org/nsedoc/scripts/telnet-brute.html) — Performs brute-force password auditing against Telnet servers; requires explicit authorization. (`verified`; risk: `moderate`).
- [vnc-info](https://nmap.org/nsedoc/scripts/vnc-info.html) — Queries a VNC server for its protocol version and supported security types. (`verified`; risk: `low`).
- [vulners](https://nmap.org/nsedoc/scripts/vulners.html) — Queries the vulners.com API for known vulnerabilities matching software versions detected during a scan; sends version data to a third-party service. (`verified`; risk: `moderate`).

### Official resources

- [Ncrack](https://nmap.org/ncrack/) — A high-speed network authentication cracking tool for auditing password strength of SSH, FTP, Telnet, HTTP, SMB, POP3, and other services; use only with explicit authorization. (`verified`; risk: `high`).
- [Nmap documentation](https://nmap.org/docs.html) — The official documentation index for Nmap installation, usage, reference material, and related topics. (`verified`; risk: `informational`).
- [Nmap Network Scanning book](https://nmap.org/book/) — The official online book covering Nmap discovery, port scanning, service detection, and output. (`verified`; risk: `informational`).
- [Nmap official website](https://nmap.org/) — The official home of Nmap, including downloads, documentation, news, and project information. (`verified`; risk: `informational`).
- [Nmap source repository](https://github.com/nmap/nmap) — The upstream source repository for Nmap and its maintained project files. (`verified`; risk: `informational`).
- [Nping](https://nmap.org/nping/) — An open-source tool for generating network packets for probing, analysis, and response-time measurement; part of the Nmap project. (`verified`; risk: `moderate`).

### Reporting and visualization

- [DefectDojo](https://github.com/DefectDojo/django-DefectDojo) — An open-source vulnerability management platform for tracking, measuring, and reporting security findings across tools. (`verified`; risk: `low`).
- [Dradis Framework Community Edition](https://github.com/dradis/dradis-ce) — Collaborative reporting and issue-tracking framework used to organize penetration test findings and evidence. (`verified`; risk: `low`).
- [Faraday](https://github.com/infobyte/faraday) — Open-source vulnerability management and security-workflow platform that aggregates findings from multiple assessment tools. (`verified`; risk: `low`).
- [IVRE](https://github.com/ivre/ivre) — An open-source network recon framework that can store, enrich, query, and visualize scan results. (`verified`; risk: `moderate`).
- [Nmap XML output reference](https://nmap.org/book/man-output.html) — The official explanation of Nmap output formats, including XML as a machine-readable integration format. (`verified`; risk: `informational`).

### Tools

- [arp-scan](https://github.com/royhills/arp-scan) — An ARP-scanning tool that discovers and fingerprints hosts on a local network segment. (`verified`; risk: `moderate`).
- [asnmap](https://github.com/projectdiscovery/asnmap) — A CLI and library from ProjectDiscovery for ASN and IP-range lookups used in perimeter mapping. (`verified`; risk: `moderate`).
- [DNSRecon](https://github.com/darkoperator/dnsrecon) — A Python DNS enumeration tool supporting standard and zone-transfer-based name enumeration. (`verified`; risk: `moderate`).
- [dnsx](https://github.com/projectdiscovery/dnsx) — A DNS toolkit from ProjectDiscovery for DNS record lookups, brute-forcing, and service discovery. (`verified`; risk: `moderate`).
- [Enum4linux-ng](https://github.com/cddmp/enum4linux-ng) — A modern fork of enum4linux for enumerating information from Windows/Samba systems via SMB, LDAP, and RPC. (`verified`; risk: `moderate`).
- [EyeWitness](https://github.com/RedSiege/EyeWitness) — A tool for capturing screenshots, HTTP headers, and metadata from web hosts for attack-surface review. (`verified`; risk: `moderate`).
- [gowitness](https://github.com/sensepost/gowitness) — A web screenshot utility that captures visual records of discovered web assets. (`verified`; risk: `moderate`).
- [hping3](https://www.hping.org/) — A network tool for sending custom TCP/IP packets and analyzing responses across protocols. (`verified`; risk: `moderate`).
- [httpx](https://github.com/projectdiscovery/httpx) — An HTTP probing and technology-detection tool from ProjectDiscovery for inspecting web servers and endpoints. (`verified`; risk: `moderate`).
- [ike-scan](https://github.com/royhills/ike-scan) — A command-line and library tool for discovering and fingerprinting IKE VPN servers. (`verified`; risk: `moderate`).
- [Katana](https://github.com/projectdiscovery/katana) — A next-generation web crawling and spidering tool from ProjectDiscovery for mapping site structure and endpoints. (`verified`; risk: `moderate`).
- [Masscan](https://github.com/robertdavidgraham/masscan) — A high-speed port scanner; use only with carefully scoped authorization and rate controls. (`verified`; risk: `high`).
- [Massdns](https://github.com/blechschmidt/massdns) — A high-performance DNS stub resolver used to mass-resolve large DNS lists during reconnaissance. (`verified`; risk: `moderate`).
- [Naabu](https://github.com/projectdiscovery/naabu) — A port scanning tool from ProjectDiscovery that can be used in an authorized asset-discovery workflow. (`verified`; risk: `moderate`).
- [Nikto](https://github.com/sullo/nikto) — A classic web server scanner that checks for dangerous files, outdated server software, and common misconfigurations. (`verified`; risk: `moderate`).
- [Nmap](https://nmap.org/download.html) — A network discovery and security auditing utility used for host discovery and service inventory. (`verified`; risk: `moderate`).
- [Nuclei](https://github.com/projectdiscovery/nuclei) — Template-based vulnerability scanner from ProjectDiscovery for authorized security assessments. (`verified`; risk: `high`).
- [OWASP Amass](https://github.com/owasp-amass/amass) — An open-source attack surface mapping and external asset discovery tool maintained by OWASP. (`verified`; risk: `moderate`).
- [OWASP ZAP](https://github.com/zaproxy/zaproxy) — The OWASP Zed Attack Proxy, an open-source web application security scanner and proxy. (`verified`; risk: `moderate`).
- [RustScan](https://github.com/bee-san/RustScan) — A fast port scanner designed to identify open ports and hand results to Nmap for service enumeration. (`verified`; risk: `moderate`).
- [Shuffledns](https://github.com/projectdiscovery/shuffledns) — A high-performance wildcard-aware subdomain bruteforcing tool from ProjectDiscovery. (`verified`; risk: `moderate`).
- [SpiderFoot](https://github.com/smicallef/spiderfoot) — An open-source OSINT automation platform that correlates data from hundreds of public sources. (`verified`; risk: `moderate`).
- [sqlmap](https://github.com/sqlmapproject/sqlmap) — An automated SQL injection detection and exploitation tool; intended strictly for authorized security assessments. (`verified`; risk: `high`).
- [sslscan](https://github.com/rbsec/sslscan) — Command-line tool that probes SSL/TLS services and reports supported protocols and cipher suites. (`verified`; risk: `moderate`).
- [Subfinder](https://github.com/projectdiscovery/subfinder) — A fast subdomain enumeration tool from ProjectDiscovery designed for passive and active asset discovery. (`verified`; risk: `moderate`).
- [testssl.sh](https://github.com/drwetter/testssl.sh) — Bash-based TLS/SSL testing tool that checks service configuration, certificates, and known vulnerabilities. (`verified`; risk: `moderate`).
- [theHarvester](https://github.com/laramies/theHarvester) — An OSINT tool that gathers e-mails, subdomains, hosts, employee names, and open ports from public sources. (`verified`; risk: `moderate`).
- [tlsx](https://github.com/projectdiscovery/tlsx) — A fast TLS grabber and analyzer from ProjectDiscovery for inspecting TLS certificates and cipher configurations. (`verified`; risk: `moderate`).
- [uncover](https://github.com/projectdiscovery/uncover) — A wrapper around internet search engines from ProjectDiscovery for discovering exposed assets associated with a target. (`verified`; risk: `moderate`).
- [Wapiti](https://github.com/wapiti-scanner/wapiti) — A web application vulnerability scanner that crawls sites and audits for common web flaws. (`verified`; risk: `moderate`).
- [WPScan](https://github.com/wpscanteam/wpscan) — A WordPress-focused security scanner that enumerates plugins, themes, users, and known vulnerabilities. (`verified`; risk: `moderate`).
- [ZGrab2](https://github.com/zmap/zgrab2) — A fast, modular TLS and application-layer service scanner from the ZMap project, used for large-scale internet measurement. (`verified`; risk: `moderate`).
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

See [CONTRIBUTING.md](CONTRIBUTING.md), [DEPRECATION.md](DEPRECATION.md), [PLAN.md](PLAN.md), [TODO.md](TODO.md), and [APPLYING.md](APPLYING.md).

## Safety and responsible use

Only perform discovery, port enumeration, service detection, or NSE checks on systems for which you have explicit authorization. Network scans can disrupt fragile services, trigger monitoring, expose sensitive information, or violate policy and law. NSE scripts are executable code and are not sandboxed by Nmap. Review scripts and their effects before running them, and do not assume a category label makes a script harmless.

This repository does not provide a hosted scanner, target list, stealth workflow, exploit payloads, or unattended scanning automation. Read [SECURITY.md](SECURITY.md) and [docs/security.md](docs/security.md).

## Contributing

Suggestions and pull requests are welcome. Submit one resource per catalog entry, use its canonical upstream URL, include a factual description, and leave verification fields as `pending` unless you personally checked the resource. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License and third-party rights

The project code, documentation, and catalog data are licensed under the [MIT License](LICENSE). Third-party resources listed in the catalog remain under their own upstream licenses; linking to a resource does not grant permission to redistribute it. Recorded `upstream.license` values reflect what was verified for each project and should not be assumed to be license-compatible. See [LICENSE.PRESERVE.md](LICENSE.PRESERVE.md) for guidance on handling upstream content.
