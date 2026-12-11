# Operating-system detection

Nmap's OS detection (`-O`) fingerprints a host's TCP/IP stack to guess the operating system.

## Purpose and scope

This guide explains `-O` methodology, accuracy limits, and complementary host-level scripts. It does not cover credential attacks or exploitation.

## Prerequisites

- Written authorization; OS detection requires at least one open and one closed TCP port.
- Root privileges (raw sockets) — without them Nmap cannot perform the required probes.
- Lab VMs with known OS versions for calibration.

## How it works

`-O` sends a series of crafted TCP, UDP, and ICMP probes and compares responses against `nmap-os-fingerprints`. Results report a best guess plus per-OS probability percentages:

```
Device type: general purpose
Running: Linux 5.x|6.x
OS CPE: cpe:/o:linux:linux_kernel:6.8
OS details: Linux 6.8
Network Distance: 1 hop
```

## Accuracy and limitations

- **Accuracy is probabilistic.** Multiple OS families can share stack behavior; treat the top result as a hypothesis.
- **Middleboxes distort results.** NAT, firewalls, and IPS devices rewrite TTLs, window sizes, and options — fingerprints from behind them are less reliable.
- **Virtualization and containers** may report the hypervisor or host kernel rather than the guest OS.
- It identifies the *network stack*, not installed software or patch level.

## Complementary checks

Combine `-O` with service and host-script evidence rather than relying on it alone:

```bash
# Authorized lab example
sudo nmap -O -sV --script smb-os-discovery 192.0.2.10
```

On Windows/Samba targets, `smb-os-discovery` often gives more reliable OS detail than stack fingerprinting.

## Expected output fields (XML)

`<os>` contains `<osmatch name="..." accuracy="...">`; accuracy below ~95% warrants corroboration before reporting.

## Limitations summary

- Requires open+closed ports; fully filtered hosts cannot be fingerprinted.
- Aggressive timing (`-T5`) can trigger IDS alerts — agree on timing in scope.
- Results inform prioritization, not proof.

## Related resources

- [Service detection](service-detection.md) — version-level evidence.
- Catalog: `nmap-os-fingerprints`, `smb-os-discovery`, `smb2-security-mode`, `ike-version`.

## References

- Nmap OS detection: <https://nmap.org/book/osscan-methods.html>
