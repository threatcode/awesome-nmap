from pathlib import Path

import pytest

from awesome_nmap.nmapxml import NmapXMLError, iter_ports, parse_file, parse_xml

FIXTURE = Path(__file__).parent / "fixtures" / "nmap-sample.xml"


def test_parse_file_produces_inventory():
    inventory = parse_file(FIXTURE)
    assert inventory["scanner"] == "nmap"
    assert inventory["version"] == "7.94"
    assert len(inventory["hosts"]) == 3
    assert inventory["runstats"]["hosts"] == {"up": "2", "down": "1", "total": "3"}


def test_host_addresses_and_hostnames():
    inventory = parse_file(FIXTURE)
    first = inventory["hosts"][0]
    assert first["status"] == "up"
    assert first["addresses"] == [{"addr": "192.0.2.10", "addrtype": "ipv4"}]
    assert first["hostnames"][0] == {"name": "lab-a.example.test", "type": "PTR"}
    assert inventory["hosts"][1]["addresses"][0]["addrtype"] == "ipv6"


def test_ports_cover_tcp_udp_and_states():
    inventory = parse_file(FIXTURE)
    first = inventory["hosts"][0]
    states = {port["portid"]: port["state"] for port in first["ports"]}
    assert states["22"] == "open"
    assert states["443"] == "closed"
    assert states["8080"] == "filtered"
    udp = next(port for port in first["ports"] if port["protocol"] == "udp")
    assert udp["portid"] == "53"
    assert udp["state"] == "open|filtered"


def test_service_and_script_metadata():
    inventory = parse_file(FIXTURE)
    first = inventory["hosts"][0]
    ssh = next(port for port in first["ports"] if port["portid"] == "22")
    assert ssh["service"]["name"] == "ssh"
    assert ssh["service"]["product"] == "OpenSSH"
    assert ssh["service"]["cpe"] == "cpe:/a:openbsd:openssh:9.6"
    assert first["scripts"] == [
        {"id": "ssh-hostkey", "output": "2048 SHA256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa (RSA)"}
    ]
    second = inventory["hosts"][1]
    https = second["ports"][0]
    assert https["service"]["tunnel"] == "ssl"
    assert https["scripts"] == [{"id": "ssl-cert", "output": "Subject: commonName=lab-b.example.test"}]


def test_down_host_has_no_ports():
    inventory = parse_file(FIXTURE)
    down = inventory["hosts"][2]
    assert down["status"] == "down"
    assert "ports" not in down


def test_iter_ports_filters_by_state():
    inventory = parse_file(FIXTURE)
    open_ports = list(iter_ports(inventory, state="open"))
    assert len(open_ports) == 3
    all_ports = list(iter_ports(inventory))
    assert len(all_ports) == 6


def test_malformed_xml_raises():
    with pytest.raises(NmapXMLError, match="malformed XML"):
        parse_xml("<nmaprun><host>")
    with pytest.raises(NmapXMLError, match="expected a <nmaprun>"):
        parse_xml("<html></html>")


def test_missing_file_raises(tmp_path):
    with pytest.raises(NmapXMLError, match="cannot read"):
        parse_file(tmp_path / "absent.xml")


def test_namespaced_document_parses():
    text = (
        '<?xml version="1.0"?>'
        '<n:nmaprun xmlns:n="urn:test">'
        '<n:host><n:status state="up"/><n:address addr="192.0.2.1" addrtype="ipv4"/></n:host>'
        "</n:nmaprun>"
    )
    inventory = parse_xml(text)
    assert inventory["hosts"][0]["status"] == "up"


def test_empty_document_raises():
    with pytest.raises(NmapXMLError):
        parse_xml("")
