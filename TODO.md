# Implementation checklist

This checklist tracks work remaining after the initial scaffold and first
implementation pass. Completed items are recorded in `CHANGELOG.md` and `PLAN.md`.

## Repository hygiene

- [x] Repository pushed to `threatcode/awesome-nmap`; initial commit made.
- [x] `make check` equivalent run locally (validate, generate --check, pytest, ruff).
- [x] GitHub Actions pinned to immutable commit SHAs.
- [x] `.github/CODEOWNERS` added.
- [x] Create the GitHub labels referenced by issue templates (`needs-review`, `bug`, `question`).
- [ ] Enable branch protection / ruleset requiring the validation workflow and review.
- [ ] Enable private vulnerability reporting or document an alternate private contact route.
- [ ] Enable GitHub Pages for the MkDocs site (build from `main` / `gh-pages`).
- [ ] Decide whether the current NPSL is intentional for a documentation/catalog repository.
      No root `LICENSE` file exists in this checkout; resolve before tagging a release.
- [ ] Review `LICENSE.PRESERVE.md` and add a separate content license only after legal/ownership review.
- [ ] Check remaining `pending` catalog URLs manually and review link-check failures.

## Catalog quality

- [ ] Review every `pending` entry and flip `verification.status` only after checking it.
- [ ] Add resources only after relevance and quality review.
- [ ] Record canonical upstream project URL, not link aggregators where possible.
- [ ] Verify upstream license and do not infer a license from a badge or repository name.
- [ ] Assign risk level and authorization requirements for operational resources.
- [ ] Keep `maintenance.status` separate from `verification.status`.
- [ ] Remove duplicates and document renamed/moved resources.
- [ ] Expand NSE coverage carefully; never mark a script safe based on category alone.

## Documentation

- [ ] Have an Nmap-experienced reviewer verify scan terminology, NSE category descriptions, and guide accuracy.
- [ ] Test local-only command examples on a controlled machine.
- [ ] Review all guides for clear authorization language.
- [ ] Consider additional guides (port enumeration, service detection, OS detection, TLS/DNS assessment) as demand grows.

## Release

- [ ] Choose release version and date; follow `RELEASE.md`.
- [ ] Update `CHANGELOG.md`.
- [ ] Confirm README generator output is committed.
- [ ] Tag release only after all checks pass.
- [ ] Add GitHub release notes and announce contribution guidelines.

## Future distribution

- [ ] Review package publishing permissions and trusted publishing before releasing to PyPI.
- [ ] Keep website data generated from the YAML catalog (already enforced via `hooks.py`).
