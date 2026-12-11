# DNS assessment

DNS assessment enumerates name-service configuration on authorized infrastructure: records, zone transfers, recursion, and service discovery.

## Purpose and scope

This guide covers DNS-focused checks for assets inside the assessment scope. External DNS data collection (certificate transparency, passive DNS) is out of scope here.

## Prerequisites

- Written authorization naming the DNS servers and zones in scope.
- Confirmation of whether zone-transfer attempts and recursion tests are permitted — these are the intrusive parts.
- Lab DNS server for practice (e.g., a containerized `bind9` or `dnsmasq`).

## Record enumeration

Standard lookups are low-impact:

```bash
# Using catalog tools on an authorized zone
dnsx -d example.lab -a -aaaa -mx -ns -txt
```

Or via Nmap's service detection against the DNS port (usually UDP 53):

```bash
nmap -sU -p 53 -sV --script dns-recursion,dns-service-discovery 192.0.2.53
```

## Zone transfers

A successful AXFR/IXFR discloses the entire zone — a classic misconfiguration:

```bash
# dnsrecon performs AXFR attempts as part of enumeration
dnsrecon -d example.lab -t axfr

# Nmap equivalent (categorized intrusive upstream — confirm in scope)
nmap --script dns-zone-transfer -p 53 192.0.2.53
```

Only attempt against nameservers explicitly in scope; a successful transfer is a reportable finding, not a stepping stone.

## Recursion and mDNS

- `dns-recursion` checks whether a resolver answers queries for third-party names — open resolvers enable amplification abuse.
- `dns-service-discovery` (mDNS/LLMNR-style, UDP 5353) enumerates services a host advertises on the local segment.

## Brute-force subdomain enumeration

Wildcard-aware tools reduce noise:

```bash
shuffledns -d example.lab -list subdomains.txt -resolver 192.0.2.53
```

Compare results against known-good names to detect wildcard DNS before trusting brute-force output.

## Expected output

Record sets (A/AAAA/MX/NS/TXT/SOA), AXFR success/failure, recursion verdicts, and lists of discovered names/services.

## Limitations

- DNS responses can be split-horizon: internal and external views differ legitimately.
- DNSSEC validation status is a separate check not covered by basic enumeration.
- Rate-limit DNS brute-forcing; resolvers may throttle or block.

## Related resources

- [Network discovery](network-discovery.md) — where DNS fits in the workflow.
- [Service detection](service-detection.md) — `-sV` on port 53.
- Catalog: `dnsx`, `shuffledns`, `dnsrecon`, `massdns`, `dns-zone-transfer`, `dns-recursion`, `dns-service-discovery`.

## References

- NSEDoc `dns-zone-transfer`: <https://nmap.org/nsedoc/scripts/dns-zone-transfer.html>
- RFC 1035 (DNS): <https://datatracker.ietf.org/doc/html/rfc1035>
