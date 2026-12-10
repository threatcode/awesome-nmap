# Applying this repository scaffold

This document describes how the scaffold archive was originally merged into the
existing `threatcode/awesome-nmap` checkout. The repository now has a root
`LICENSE` file (MIT); the earlier scaffolding intentionally omitted one to avoid
overwriting an upstream file that did not exist in this checkout.

## Development setup

```bash
git clone https://github.com/threatcode/awesome-nmap.git
cd awesome-nmap
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
make check
```

Review changes before committing. All catalog entries are verified
(`verification.status: verified`, checked 2026-12-11). See
`LICENSE.PRESERVE.md` for rules about upstream and third-party content.
