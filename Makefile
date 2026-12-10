.PHONY: install test lint validate generate check links docs

install:
	python -m pip install -e '.[dev]'

test:
	pytest

lint:
	ruff check src tests

validate:
	awesome-nmap validate

generate:
	awesome-nmap generate

check:
	awesome-nmap validate
	awesome-nmap generate --check
	pytest
	ruff check src tests

links:
	awesome-nmap check-links --only-verified --timeout 12

docs:
	python -m pip install -e '.[docs]'
	mkdocs build --strict
