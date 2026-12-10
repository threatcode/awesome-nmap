# Nmap output formats

Nmap supports human-readable output and several file formats. For programmatic integrations, XML is generally the preferred format because it is structured and designed to be parsed by software. Nmap documents grepable output (`-oG`) as deprecated.

## Recommended handling

- Preserve original XML output as evidence for the assessment, subject to the engagement's retention policy.
- Parse XML using a maintained parser or a well-tested standard XML library.
- Treat all output as untrusted input when processing files from other people or systems.
- Escape output before rendering it in HTML.
- Avoid storing credentials, personal information, or sensitive topology longer than necessary.
- Record tool version, scan timestamp, authorized scope, and relevant options separately where appropriate.

## Illustrative command

For a local machine you administer, an XML output file can be created with a local-only target:

```bash
nmap -sT -sV -oX localhost.xml 127.0.0.1
```

This example is not a recommendation to scan any other target. Use the approved scan technique and scope in your environment.

Reference: [Nmap Output](https://nmap.org/book/man-output.html).
