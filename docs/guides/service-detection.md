# Service detection

Service detection identifies the application and version running on an open port.

## Purpose and scope

This guide covers Nmap's version-detection engine (`-sV`), NSE service probes, and interpreting results. It does not cover active vulnerability probing — see [Authorized vulnerability assessment](authorized-assessment.md).

## Prerequisites

- Written authorization for the target and ports.
- An agreed rate limit; version detection sends additional probes per port.
- Lab services for practice (e.g., `python3 -m http.server`, `ncat --ssl`).

## How `-sV` works

After the port scan, Nmap probes each open port with protocol-specific payloads and matches responses against `nmap-service-probes`. Results look like:

```
22/tcp  open  ssh     OpenSSH 9.6p1 Ubuntu 3ubuntu13 (protocol 2.0)
80/tcp  open  http    Apache httpd 2.4.58 ((Ubuntu))
443/tcp open  ssl/http nginx 1.24.0
```

Confidence appears as a number in verbose output; a low-confidence match is a guess, not a fact.

## Practical flags

- `--version-intensity 0-9`: probe depth (default 7). Higher intensity sends more probes — confirm it is in scope.
- `--version-all`: equivalent to intensity 9 plus additional probes.
- `-sV --version-trace`: shows the probe/response exchange for debugging.

## NSE service scripts

Targeted scripts often give better data than blanket `-sV`:

```bash
# Authorized lab example
nmap -p 443 --script ssl-cert,ssl-enum-ciphers 192.0.2.10
nmap -p 22 --script ssh-hostkey,ssh2-enum-algos 192.0.2.10
```

`ssl-enum-ciphers` is noisy (categorized `intrusive` upstream) — use it only where probing intensity is approved. See the [NSE guide](../nse-guide.md) for category semantics.

## Expected output

Version strings, product names, and sometimes CPE identifiers in XML output (`<service product="..." version="..." cpe="...">`). The `cpe` attribute is what downstream tools like `vulners` use for vulnerability matching.

## Limitations

- Custom or uncommon services often return `unknown`.
- Version strings can be spoofed or genericized by banners.
- Every probe is a packet — intensity and script choice are part of the rules of engagement.

## Related resources

- [TLS assessment](tls-assessment.md) — deeper TLS-specific checks.
- Catalog: `nmap-service-probes`, `nmap-service-version`, `http-title`, `ssl-cert`.

## References

- Nmap service/version detection: <https://nmap.org/book/vscan-fileformat.html>
- Service probes file format: <https://nmap.org/book/vscan-fileformat.html>
