# Nmap Scripting Engine (NSE) guide

NSE allows scripts to extend Nmap for discovery, service enumeration, and other network checks. Scripts are generally written in Lua and run with Nmap's privileges and network access. They are not sandboxed.

## Official category names

Nmap documents the following categories: `auth`, `broadcast`, `brute`, `default`, `discovery`, `dos`, `exploit`, `external`, `fuzzer`, `info`, `intrusive`, `malware`, `safe`, `version`, and `vuln`.

The category names are upstream metadata, not a complete guarantee of operational safety. Review each script's source, documentation, arguments, network effects, and upstream history before use. A script tagged `safe` can still generate traffic or disclose information; a `default` script set is not a blanket safety guarantee.

## Review checklist

- Is the script from the official Nmap distribution or a trusted upstream?
- Does the script perform authentication attempts, state changes, fuzzing, or exploit checks?
- Does it contact third-party services or disclose target information?
- What arguments does it accept, and do any enable more intrusive behavior?
- Does the target owner approve the exact script and test window?
- Can the same objective be met with a lower-impact method?

## Catalog policy

This repository links to official NSE references and carefully reviewed script collections. It does not mirror third-party scripts or execute them in CI. Individual script entries should include upstream provenance and an explicit risk review.

References: [NSE documentation](https://nmap.org/book/nse.html), [NSE categories](https://nmap.org/nsedoc/categories/), [NSE script reference](https://nmap.org/nsedoc/).
