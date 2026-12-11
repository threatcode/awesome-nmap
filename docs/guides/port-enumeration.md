# Port enumeration

Port enumeration determines which TCP and UDP ports are open, closed, or filtered on authorized hosts.

## Purpose and scope

This guide explains port-scanning concepts and common Nmap scan types. It does not cover firewall evasion, decoy scans, or fragmentation techniques intended to bypass security controls.

## Prerequisites

- Written authorization for the target host(s) and port range.
- An isolated lab target for practice (e.g., a VM running `ncat -l` or any service).
- Root/sudo privileges for raw-socket scan types (`-sS`, `-sU`).

## TCP scan types

| Scan | Flag | Mechanism | Notes |
|------|------|-----------|-------|
| SYN | `-sS` | Sends SYN, never completes handshake | Default for privileged users; stealthiest common type |
| Connect | `-sT` | Full TCP handshake via OS | Works unprivileged; slower and more visible |
| FIN/NULL/Xmas | `-sF`/`-sN`/`-sX` | Non-standard flag probes | Useful against some firewalls; many stacks respond identically |
| ACK | `-sA` | ACK probe | Maps firewall ruleset rather than open ports |

## UDP scanning

`-sU` sends UDP datagrams and interprets ICMP responses. UDP scanning is inherently slow (no response can mean open, filtered, or closed) and many services ignore malformed probes. Always pair with a reduced port list:

```bash
sudo nmap -sU --top-ports 50 -sV 192.0.2.10
```

## Authorized example

```bash
# Top 1000 TCP ports on a lab host
nmap -sS --top-ports 1000 192.0.2.10

# Full TCP range when scope explicitly allows it
sudo nmap -sS -p- --min-rate 1000 192.0.2.10
```

## Expected output

```
PORT     STATE SERVICE
22/tcp   open  ssh
80/tcp   open  http
443/tcp  open  https
```

States: `open`, `closed` (RST received), `filtered` (no response), `open|filtered` (ambiguous, common on UDP).

## Limitations

- Rate and timing matter: `--min-rate`, `-T0`–`-T5` control aggressiveness; agree on limits beforehand.
- `filtered` tells you about the firewall, not the host.
- Full `-p-` plus `-sV` on a large range is heavy traffic — scope it narrowly.

## Related resources

- [Port scanning techniques](https://nmap.org/book/man-port-scanning-techniques.html) — official Nmap reference.
- [Service detection](service-detection.md) — interpreting what is on open ports.
- Catalog: `nmap-tool`, `rustscan`, `masscan`, `naabu`, `zmap`.

## References

- Nmap reference guide: <https://nmap.org/book/man.html>
