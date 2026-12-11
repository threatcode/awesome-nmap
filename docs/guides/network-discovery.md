# Network discovery

Network discovery identifies which hosts are reachable before port or service enumeration begins.

## Purpose and scope

This guide covers host-discovery methodology only: ping sweeps, ARP discovery on local segments, and interpreting "host up" results. It does not cover port scanning or service enumeration — see [Port enumeration](port-enumeration.md) and [Service detection](service-detection.md).

## Prerequisites

- Written authorization naming the target network or address range.
- Agreement on acceptable discovery methods (ICMP, TCP, ARP) and rate limits.
- A lab environment for practice: any two VMs or containers on an isolated bridge network work.

## Concepts

Nmap determines host state with a combination of probes:

- **ARP discovery** (`-PR`, default on local Ethernet): authoritative on the local segment because ARP cannot be firewalled the same way IP can.
- **ICMP echo** (`-PE`), **timestamp** (`-PP`), and **netmask** (`-PM`) probes.
- **TCP SYN to port 443 and ACK to port 80** (`-PS443 -PA80`): effective when ICMP is filtered.
- **UDP to port 53 or 67** (`-PU53`): useful against hosts that drop most other probes.

A host is reported "up" when it answers any enabled probe. Firewalls commonly block all of them, producing false "down" results — absence of a response is not proof of absence.

## Authorized example

Scan only a lab range you control:

```bash
# Discover hosts on an isolated lab segment
nmap -sn 192.0.2.0/29

# On a local segment, ARP discovery is implicit and fast
sudo nmap -sn -PR 192.168.56.0/24
```

`192.0.2.0/29` is documentation-range space (RFC 5737); substitute your authorized lab range.

## Expected output

```
Nmap scan report for 192.0.2.10
Host is up (0.001s latency).
MAC Address: 52:54:00:12:34:56 (QEMU virtual NIC)
```

`-sn` disables port scanning; only host state and (with sufficient privileges) MAC/vendor hints are reported.

## Limitations

- Filtered hosts are invisible to unprivileged probes; a "down" result is inconclusive.
- MAC addresses only appear on the local broadcast domain.
- Large sweeps generate noticeable traffic — confirm rate limits in the rules of engagement.

## Related resources

- [Nmap book: host discovery](https://nmap.org/book/host-discovery.html) — official reference.
- [Port enumeration](port-enumeration.md) — next step after host discovery.
- Catalog: `nmap-tool`, `arp-scan`, `zmap`.

## References

- RFC 5737 — documentation IP ranges used in examples.
