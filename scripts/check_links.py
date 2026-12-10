#!/usr/bin/env python3
"""Thin wrapper around the awesome-nmap CLI.

Runs 'awesome-nmap check-links' with any extra arguments forwarded unchanged.
Requires the package to be installed (pip install -e .) or PYTHONPATH=src.
"""
import sys

from awesome_nmap.cli import main

if __name__ == "__main__":
    sys.argv = [sys.argv[0], *"check-links".split(), *sys.argv[1:]]
    main()
