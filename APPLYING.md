# Applying this repository scaffold

This archive is designed to be merged into the existing `threatcode/awesome-nmap` checkout. It intentionally omits a replacement root `LICENSE` file so the existing Nmap Public Source License file is not overwritten.

## Recommended application

```bash
git clone https://github.com/threatcode/awesome-nmap.git
cd awesome-nmap
# Extract the scaffold over this checkout, preserving the existing LICENSE.
unzip -o /path/to/awesome-nmap-full-repo.zip -d ..
git diff -- LICENSE
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
make check
```

Review the diff before committing. Do not remove or replace the existing `LICENSE` unless maintainers explicitly decide to change licensing. Review `LICENSE.PRESERVE.md` first.

The initial catalog includes candidate ecosystem links. Entries marked `pending` must be reviewed by maintainers before they are described as verified. The three individual NSE script references marked `verified` were checked against the official NSE documentation on 2026-12-11.
