# Nmap Scripting Engine (NSE) guide

NSE allows scripts to extend Nmap for discovery, service enumeration, and other network checks. Scripts are generally written in Lua and run with Nmap's privileges and network access. They are not sandboxed.

## Official category names

Nmap documents the following categories: `auth`, `broadcast`, `brute`, `default`, `discovery`, `dos`, `exploit`, `external`, `fuzzer`, `info`, `intrusive`, `malware`, `safe`, `version`, and `vuln`.

The category names are upstream metadata, not a complete guarantee of operational safety. Review each script's source, documentation, arguments, network effects, and upstream history before use. A script tagged `safe` can still generate traffic or disclose information; a `default` script set is not a blanket safety guarantee.

## Category reference

Descriptions below are condensed from the [official NSE usage documentation](https://nmap.org/book/nse-usage.html#nse-categories). The catalog records these exact upstream categories per script in its `nse.upstream_categories` field.

| Category | Upstream intent |
|----------|-----------------|
| `auth` | Authentication credentials, including bypass attempts and credential guessing |
| `broadcast` | Host discovery via local-network broadcast probes |
| `brute` | Brute-force attacks against authentication on remote services |
| `default` | Scripts selected by default during normal scans |
| `discovery` | Actively discovering network information (registries, SNMP, directories) |
| `dos` | Scripts that may cause denial of service, directly or as a side effect |
| `exploit` | Actively exploit a vulnerability |
| `external` | Send data to third-party databases or network resources |
| `fuzzer` | Send malformed or randomized fields to find unexpected behavior |
| `info` | Informational output with no specific risk classification |
| `intrusive` | Higher risk of crashing targets or consuming significant resources |
| `malware` | Test whether the target is infected by malware or backdoors |
| `safe` | Not designed to crash services, consume resources, or exploit holes |
| `version` | Version-detection extensions; run only with `-sV`, not selectable directly |
| `vuln` | Check for specific known vulnerabilities and report findings |

Category combinations matter: a script may carry several categories (for example `vuln` + `safe` + `external` for `vulners`, which reports vulnerabilities but sends version data to a third-party API). Always read the full `upstream_categories` list, not just the first entry.

## Review checklist

- Is the script from the official Nmap distribution or a trusted upstream?
- Does the script perform authentication attempts, state changes, fuzzing, or exploit checks?
- Does it contact third-party services or disclose target information?
- What arguments does it accept, and do any enable more intrusive behavior?
- Does the target owner approve the exact script and test window?
- Can the same objective be met with a lower-impact method?

## Project risk levels vs upstream categories

Catalog entries carry two separate risk signals — do not conflate them:

- **`nse.upstream_categories`**: the official NSEDoc categories above, describing how Nmap classifies the script's behavior.
- **`risk.level` / `risk.requires_authorization`**: this project's assessment of operational impact. Levels are `informational`, `low`, `moderate`, `high`, and `critical`; anything `moderate` or above requires authorization by schema rule.

A `safe`-category script with `requires_authorization: true` still needs scope approval — upstream `safe` means "unlikely to offend," not "no traffic generated." Conversely, a `vuln`-category check that only reports findings may carry a lower project risk than an `intrusive` brute-force script.

## Catalog policy

This repository links to official NSE references and carefully reviewed script collections. It does not mirror third-party scripts or execute them in CI. Individual script entries should include upstream provenance and an explicit risk review.

References: [NSE documentation](https://nmap.org/book/nse.html), [NSE categories](https://nmap.org/nsedoc/categories/), [NSE script reference](https://nmap.org/nsedoc/).
