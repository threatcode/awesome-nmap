# Nmap fundamentals

Nmap is a network discovery and security auditing tool. Its behavior depends on target scope, discovery options, scan technique, port selection, timing, privileges, service detection, and script selection.

## Core concepts

- **Host discovery:** determines which hosts appear reachable under the selected probes and network conditions.
- **Port state:** Nmap reports states such as `open`, `closed`, `filtered`, `unfiltered`, and combined states. These are observations from a particular vantage point, not permanent facts about a service.
- **Service/version detection:** sends protocol probes to help identify service names and versions.
- **OS detection:** compares observed responses with fingerprint data; results can be uncertain or affected by middleboxes.
- **NSE:** extends Nmap through scripts. Scripts are code and require review before use.
- **Timing:** affects how quickly probes are sent and how the scanner reacts to latency and packet loss. Aggressive timing can disrupt fragile systems or create incomplete results.

## Interpret results carefully

A port reported as `filtered` does not necessarily mean a firewall rule is the only cause. A service banner can be misleading. A version match may be approximate. Record scan time, vantage point, options, and authorization context when interpreting findings.

## Recommended learning path

1. Read the [official reference guide](https://nmap.org/book/man.html).
2. Learn port states and host discovery — see [Network discovery](guides/network-discovery.md) and [Port enumeration](guides/port-enumeration.md).
3. Study service/version detection — see [Service detection](guides/service-detection.md).
4. Learn XML output and parsing — see [Output formats](output-formats.md).
5. Read the NSE safety guidance before selecting scripts — see [NSE guide](nse-guide.md).
6. Practice only in a controlled lab.
