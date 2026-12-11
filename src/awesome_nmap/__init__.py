"""Catalog tooling for the Awesome Nmap resource directory."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("awesome-nmap-catalog")
except PackageNotFoundError:  # running from a source checkout without install metadata
    __version__ = "0.0.0+local"
