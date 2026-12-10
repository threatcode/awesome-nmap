# Release checklist

Use this checklist when preparing a tagged release. Do not publish a release
without explicit maintainer authorization.

## Pre-release

- [ ] `make check` passes locally on a clean checkout (`validate`, `generate --check`, `pytest`, `ruff`).
- [ ] `mkdocs build --strict` succeeds (`make docs` or `pip install -e '.[docs]' && mkdocs build --strict`).
- [ ] `awesome-nmap validate` reports zero errors.
- [ ] `awesome-nmap duplicates` reports no ID/URL/name collisions.
- [ ] `awesome-nmap generate --check` passes; README generated block is committed.
- [ ] `CHANGELOG.md` `[Unreleased]` section is moved under a dated version heading.
- [ ] `pyproject.toml` version matches the intended release.
- [ ] All catalog entries intended for release are reviewed; `pending` entries are acceptable but must not be described as verified.
- [ ] No secrets, credentials, real target inventories, or private scan output exist anywhere in the repository.
- [x] License situation is resolved: MIT `LICENSE` covers project code, documentation, and catalog data; upstream licenses are recorded per entry and `LICENSE.PRESERVE.md` guidance is followed.
- [ ] CI workflows are green on the release commit, including the scheduled link-check report reviewed by a maintainer.

## Release

- [x] Create an annotated tag `vX.Y.Z` on the release commit. (`v1.0.0` on `b478ed6`)
- [x] Push the tag only with maintainer approval.
- [x] Create the GitHub release with notes covering: catalog additions/removals, tooling changes, schema changes (if any), and known limitations.
- [ ] Verify the documentation site builds and deploys (GitHub Pages) after the tag push.
- [ ] Verify `pip install awesome-nmap-catalog` (or the chosen distribution name) installs the CLI if the package is published; otherwise document that installation is source-only.

## Post-release

- [ ] Confirm the new `[Unreleased]` section exists in `CHANGELOG.md`.
- [ ] Update `TODO.md`/`PLAN.md` statuses to reflect what shipped.
- [ ] Announce contribution guidelines and category-maintainer needs if applicable.
