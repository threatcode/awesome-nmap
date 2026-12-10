# Report examples

This directory contains derived artifacts produced from the synthetic sample
scan in [`../xml/scan-sample.xml`](../xml/scan-sample.xml). All addresses use
documentation ranges (RFC 5737 / RFC 3849) and contain no real network data.

## `inventory.json`

A parsed host/service inventory produced by `awesome_nmap.nmapxml`:

```python
from awesome_nmap.nmapxml import iter_ports, parse_file

inventory = parse_file("examples/xml/scan-sample.xml")
for host, port in iter_ports(inventory, state="open"):
    print(host["addresses"][0]["addr"], port["portid"], port.get("service", {}).get("name"))
```

Regenerate it deterministically with:

```bash
python - <<'PY'
import json
from awesome_nmap.nmapxml import parse_file
print(json.dumps(parse_file("examples/xml/scan-sample.xml"), indent=2))
PY
```

## HTML reports

Nmap can emit HTML directly (`-oX` is preferred for pipelines; `--webxml`/stylesheet
output is a presentation format). Treat any report containing real scan data as
sensitive: store it according to your data-handling policy and never commit it.
