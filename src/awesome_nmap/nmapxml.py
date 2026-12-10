"""Parser for Nmap XML output.

Produces a plain-dict inventory from an Nmap XML document. The parser is
offline, uses only the standard library, tolerates XML namespaces, and never
executes or interprets scan content beyond extracting text fields.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


class NmapXMLError(Exception):
    """Raised when an Nmap XML document cannot be parsed."""


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _children(element: ET.Element, name: str) -> list[ET.Element]:
    return [child for child in element if _local(child.tag) == name]


def _child(element: ET.Element, name: str) -> ET.Element | None:
    for child in element:
        if _local(child.tag) == name:
            return child
    return None


def _attr(element: ET.Element | None, name: str) -> str | None:
    if element is None:
        return None
    value = element.get(name)
    return value if value not in (None, "") else None


def _parse_address(element: ET.Element) -> dict[str, str]:
    return {"addr": element.get("addr", ""), "addrtype": element.get("addrtype", "")}


def _parse_hostname(element: ET.Element) -> dict[str, str]:
    return {"name": element.get("name", ""), "type": element.get("type", "")}


def _parse_service(element: ET.Element) -> dict[str, Any]:
    service: dict[str, Any] = {}
    for key in ("name", "product", "version", "extrainfo", "hostname", "ostype", "devicetype", "method", "conf", "tunnel"):
        value = _attr(element, key)
        if value is not None:
            service[key] = value
    cpe = _child(element, "cpe")
    if cpe is not None and cpe.text:
        service["cpe"] = cpe.text.strip()
    return service


def _parse_script(element: ET.Element) -> dict[str, str]:
    result: dict[str, str] = {}
    script_id = _attr(element, "id")
    if script_id:
        result["id"] = script_id
    output = _attr(element, "output")
    if output:
        result["output"] = output
    return result


def _parse_port(element: ET.Element) -> dict[str, Any]:
    port: dict[str, Any] = {
        "protocol": element.get("protocol", ""),
        "portid": element.get("portid", ""),
    }
    state = _child(element, "state")
    if state is not None:
        port["state"] = state.get("state", "")
        reason = state.get("reason")
        if reason:
            port["reason"] = reason
        reason_ttl = state.get("reason_ttl")
        if reason_ttl:
            port["reason_ttl"] = reason_ttl
    service = _child(element, "service")
    if service is not None:
        port["service"] = _parse_service(service)
    scripts = [_parse_script(child) for child in _children(element, "script")]
    scripts = [script for script in scripts if script]
    if scripts:
        port["scripts"] = scripts
    return port


def _parse_host(element: ET.Element) -> dict[str, Any]:
    host: dict[str, Any] = {}
    status = _child(element, "status")
    if status is not None:
        host["status"] = status.get("state", "")
        reason = status.get("reason")
        if reason:
            host["reason"] = reason
    addresses = [_parse_address(child) for child in _children(element, "address")]
    if addresses:
        host["addresses"] = addresses
    hostnames_element = _child(element, "hostnames")
    hostnames = (
        [_parse_hostname(child) for child in _children(hostnames_element, "hostname")]
        if hostnames_element is not None
        else []
    )
    if hostnames:
        host["hostnames"] = hostnames
    ports_element = _child(element, "ports")
    if ports_element is not None:
        ports = [_parse_port(child) for child in _children(ports_element, "port")]
        host["ports"] = ports
    script_elements = list(_children(element, "script"))
    hostscript = _child(element, "hostscript")
    if hostscript is not None:
        script_elements.extend(_children(hostscript, "script"))
    scripts = [script for script in (_parse_script(child) for child in script_elements) if script]
    if scripts:
        host["scripts"] = scripts
    return host


def parse_xml(text: str) -> dict[str, Any]:
    """Parse an Nmap XML document from a string."""
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        raise NmapXMLError(f"malformed XML: {exc}") from exc
    if _local(root.tag) != "nmaprun":
        raise NmapXMLError(f"expected a <nmaprun> root element, found <{_local(root.tag)}>")

    inventory: dict[str, Any] = {"hosts": []}
    for key in ("scanner", "args", "start", "version", "profile_name"):
        value = root.get(key)
        if value is not None:
            inventory[key] = value

    hosts = [_parse_host(child) for child in _children(root, "host")]
    inventory["hosts"] = hosts

    runstats = _child(root, "runstats")
    if runstats is not None:
        finished = _child(runstats, "finished")
        stats: dict[str, Any] = {}
        if finished is not None:
            timestr = finished.get("timestr")
            if timestr:
                stats["finished"] = timestr
            try:
                stats["elapsed"] = float(finished.get("elapsed", "0"))
            except ValueError:
                stats["elapsed"] = None
        hoststats = _child(runstats, "hosts")
        if hoststats is not None:
            stats["hosts"] = {
                "up": hoststats.get("up", "0"),
                "down": hoststats.get("down", "0"),
                "total": hoststats.get("total", "0"),
            }
        if stats:
            inventory["runstats"] = stats
    return inventory


def parse_file(path: str | Path) -> dict[str, Any]:
    """Parse an Nmap XML file from disk."""
    file_path = Path(path)
    try:
        text = file_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise NmapXMLError(f"cannot read {file_path}: {exc}") from exc
    return parse_xml(text)


def iter_ports(inventory: dict[str, Any], state: str | None = None):
    """Yield ``(host, port)`` pairs, optionally filtered by port state."""
    for host in inventory.get("hosts", []):
        for port in host.get("ports", []):
            if state is None or port.get("state") == state:
                yield host, port
