# Implementation checklist

This checklist tracks work remaining after the initial scaffold and first
implementation pass. Completed items are recorded in `CHANGELOG.md`; current
capabilities are summarized in `PLAN.md`.

## Repository hygiene

- [x] Repository pushed to `threatcode/awesome-nmap`; initial commit made.
- [x] `make check` equivalent run locally (validate, generate --check, pytest, ruff).
- [x] GitHub Actions pinned to immutable commit SHAs.
- [x] `.github/CODEOWNERS` added.
- [x] Create the GitHub labels referenced by issue templates (`needs-review`, `bug`, `question`).
- [x] Enable branch protection on `main` requiring validate/build/pip-audit checks and one review.
- [x] Enable private vulnerability reporting via GitHub.
- [x] Enable GitHub Pages; site deploys via `.github/workflows/pages.yml`.
- [x] Decide whether the current NPSL is intentional for a documentation/catalog repository.
      Resolved: MIT `LICENSE` added for project code, docs, and catalog data.
      Third-party/upstream licenses remain governed by their own terms;
      `LICENSE.PRESERVE.md` guidance still applies to linked content.
- [x] Check remaining `pending` catalog URLs manually and review link-check failures.
      One broken URL found and fixed (`port-scanning-techniques.html` → `man-port-scanning-techniques.html`).

## Catalog quality

- [x] Review every `pending` entry and flip `verification.status` only after checking it.
      All 48 entries verified on 2026-12-11; maintenance statuses set from upstream activity.
- [ ] Add resources only after relevance and quality review.
- [ ] Record canonical upstream project URL, not link aggregators where possible.
- [ ] Verify upstream license and do not infer a license from a badge or repository name.
- [ ] Assign risk level and authorization requirements for operational resources.
- [ ] Keep `maintenance.status` separate from `verification.status`.
- [ ] Remove duplicates and document renamed/moved resources.
- [ ] Expand NSE coverage carefully; never mark a script safe based on category alone.

## Documentation

- [x] Core guides added: authorized assessment, network discovery, port enumeration,
      service detection, OS detection, web service discovery, TLS assessment, DNS assessment.
- [ ] Have an Nmap-experienced reviewer verify scan terminology, NSE category descriptions, and guide accuracy.
- [ ] Test local-only command examples on a controlled machine.
- [ ] Review all guides for clear authorization language.
- [ ] Consider additional guides (e.g., web vulnerability assessment methodology,
      reporting workflows, automation pipelines) as demand grows.

## Release

- [ ] Choose release version and date; follow `RELEASE.md`.
- [ ] Update `CHANGELOG.md`.
- [ ] Confirm README generator output is committed.
- [ ] Tag release only after all checks pass.
- [ ] Add GitHub release notes and announce contribution guidelines.

## Future distribution

- [x] Package published to PyPI as `awesome-nmap-catalog`; tag-triggered release workflow added (`release.yml`, `PYPI_API_TOKEN` secret).
- [x] Migrate PyPI publishing to trusted publishing (OIDC) and remove the long-lived
      `PYPI_API_TOKEN` secret. `release.yml` now requests `id-token: write` and
      publishes without a password. Maintainers must register the trusted
      publisher for the `pypi` environment on PyPI before the next release tag.
- [ ] Keep website data generated from the YAML catalog (already enforced via `hooks.py`).
