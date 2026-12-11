# Nmap output formats

Nmap supports human-readable output and several file formats. For programmatic integrations, XML is generally the preferred format because it is structured and designed to be parsed by software. Nmap documents grepable output (`-oG`) as deprecated.

## Recommended handling

- Preserve original XML output as evidence for the assessment, subject to the engagement's retention policy.
- Parse XML using a maintained parser or a well-tested standard XML library.
- Treat all output as untrusted input when processing files from other people or systems.
- Escape output before rendering it in HTML.
- Avoid storing credentials, personal information, or sensitive topology longer than necessary.
- Record tool version, scan timestamp, authorized scope, and relevant options separately where appropriate.

## Parsing XML in Python

This project ships `awesome_nmap.nmapxml`, an offline parser that turns Nmap XML into host and service inventories:

```python
from awesome_nmap.nmapxml import parse_file, iter_ports

inventory = parse_file("scan.xml")
for host in inventory["hosts"]:
    print(host.get("addresses"), host.get("status"))
for host, port in iter_ports(inventory, state="open"):
    print(host, port["portid"], port.get("service", {}).get("name"))
```

`parse_xml` parses from a string, `parse_file` from disk, and `iter_ports` yields `(host, port)` pairs optionally filtered by state. It handles multiple hosts, TCP/UDP, open/closed/filtered states, IPv4/IPv6, host scripts, missing fields, and raises `NmapXMLError` on malformed input. A synthetic fixture lives at `tests/fixtures/nmap-sample.xml`, and a parsed example at `examples/reports/inventory.json`.

## Illustrative command

For a local machine you administer, an XML output file can be created with a local-only target:

```bash
nmap -sT -sV -oX localhost.xml 127.0.0.1
```

This example is not a recommendation to scan any other target. Use the approved scan technique and scope in your environment.

Reference: [Nmap Output](https://nmap.org/book/man-output.html).
