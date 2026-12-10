# FAQ

## Does this repository run Nmap?

No. It is a curated resource catalog and local catalog-management CLI. It does not execute scans or NSE scripts.

## Are all catalog entries verified?

No. Starter entries are marked `pending`. Maintainers should verify the target page and content before setting `verification.status` to `verified`.

## Does `safe` mean an NSE script cannot cause harm?

No. Review individual scripts and obtain authorization for the exact activity. NSE scripts are executable code and are not sandboxed.

## Why prefer XML output?

Nmap documents XML as a stable, structured format for software integration and describes grepable output as deprecated.

## Can I add a commercial tool?

Yes, if it is genuinely useful, directly relevant, described objectively, and clearly identified as commercial where appropriate. Do not add affiliate links.
