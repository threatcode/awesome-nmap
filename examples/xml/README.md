# XML examples

The repository intentionally avoids committing real scan output. Use synthetic samples or sanitized outputs from systems for which you have permission.

Nmap's XML format is documented in the [Nmap Output chapter](https://nmap.org/book/man-output.html). The minimal document below is illustrative and is not a complete Nmap-generated file.

```xml
<?xml version="1.0"?>
<nmaprun scanner="nmap" args="nmap -sT 127.0.0.1" start="0" version="example">
  <host>
    <status state="up" reason="user-set" />
    <address addr="127.0.0.1" addrtype="ipv4" />
    <ports>
      <port protocol="tcp" portid="80">
        <state state="open" reason="syn-ack" />
        <service name="http" method="table" />
      </port>
    </ports>
  </host>
  <runstats>
    <finished time="0" timestr="illustrative" />
    <hosts up="1" down="0" total="1" />
  </runstats>
</nmaprun>
```

Do not treat the sample as a full schema fixture or use its synthetic values as real evidence.

## `scan-sample.xml`

A richer synthetic fixture covering multiple hosts, IPv4 and IPv6 addresses,
TCP and UDP ports, open/closed/filtered states, service metadata, CPE data,
NSE script output, and a down host. It is used by the parser tests in
`tests/test_nmapxml.py` and parsed into
[`../reports/inventory.json`](../reports/inventory.json) by
`awesome_nmap.nmapxml`. All addresses are documentation ranges.
