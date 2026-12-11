# TLS assessment

TLS assessment reviews certificate metadata, protocol support, and cipher configuration on authorized services.

## Purpose and scope

This guide covers passive and light-active TLS inspection: certificate details, protocol version support, and cipher enumeration. It does not cover exploiting TLS vulnerabilities or certificate impersonation.

## Prerequisites

- Written authorization for the target and port.
- Agreed probing intensity — cipher enumeration is noisier than certificate retrieval.
- Lab TLS endpoints for practice (e.g., `openssl s_server`).

## Certificate review

`ssl-cert` retrieves the server certificate without brute-forcing anything:

```bash
nmap -p 443 --script ssl-cert 192.0.2.10
```

Review subject, issuer, validity window, SANs, and key type/size. Record findings such as expired certificates, self-signed certs in production paths, or weak key sizes.

## Protocol and cipher checks

```bash
# Light check: which SSL/TLS protocol versions are accepted
nmap -p 443 --script sslv2,sslv3 192.0.2.10   # legacy protocol probes (safe category)

# Heavier check: full cipher-suite enumeration — categorized intrusive upstream
nmap -p 443 --script ssl-enum-ciphers 192.0.2.10
```

`ssl-enum-ciphers` opens many connections; use it only where probing intensity is approved. For comprehensive assessment, dedicated tools often give better output:

- `testssl.sh` — deep TLS/SSL auditing (GPL-2.0).
- `sslscan` — cipher and protocol enumeration.
- `SSLyze` — Python library for TLS scanning in automation.
- `tlsx` — fast TLS analysis from ProjectDiscovery.

## Diffie-Hellman parameters

```bash
nmap -p 443 --script ssl-dh-params 192.0.2.10
```

Flags weak ephemeral DH parameters (Logjam-class issues). Categorized `vuln` upstream.

## Expected output

Certificate fields (subject, issuer, validity, SANs, fingerprint), negotiated protocol/cipher results, and per-cipher strength grades where the tool provides them.

## Limitations

- Results describe the *endpoint's* TLS configuration at scan time; they do not test client-side validation.
- A clean scan does not prove absence of vulnerabilities — heartbleed-class bugs need specific checks (`ssl-heartbleed` exists upstream for authorized testing).
- Certificate transparency logs (crt.sh) are a complementary passive source for SAN enumeration.

## Related resources

- [Web service discovery](web-service-discovery.md) — HTTP-layer context.
- [Service detection](service-detection.md) — where TLS sits in the workflow.
- Catalog: `ssl-cert`, `ssl-enum-ciphers`, `testssl`, `sslscan`, `sslyze`, `tlsx`.

## References

- NSEDoc `ssl-cert`: <https://nmap.org/nsedoc/scripts/ssl-cert.html>
- Mozilla Server Side TLS guidance: <https://wiki.mozilla.org/Security/Server_Side_TLS>
