.PHONY: install dev test lint validate generate check links docs clean

install:
	python -m pip install -e '.[dev]'

dev:
	python -m pip install -e '.[dev,docs]'

clean:
	rm -rf .pytest_cache .ruff_cache htmlcov .coverage dist build docs/catalog site
	find . -type d -name __pycache__ -prune -exec rm -rf {} +

test:
	pytest

lint:
	ruff check src tests

validate:
	awesome-nmap validate

generate:
	awesome-nmap generate

sync-data:
	python scripts/sync_data.py

check:
	python scripts/sync_data.py --check
	awesome-nmap validate
	awesome-nmap generate --check
	pytest
	ruff check src tests

links:
	awesome-nmap check-links --only-verified --timeout 12

docs:
	python -m pip install -e '.[docs]'
	mkdocs build --strict
