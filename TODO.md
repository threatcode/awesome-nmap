# Implementation checklist

This checklist tracks work remaining before and after the initial scaffold is adopted.

## Before first push
- [ ] Copy/merge scaffold into `threatcode/awesome-nmap` without deleting the existing root `LICENSE`.
- [ ] Review every starter catalog entry and change `verification.status` from `pending` only after checking it.
- [ ] Confirm project name, owner, badges, default branch, and GitHub repository settings.
- [ ] Enable branch protection / ruleset requiring validation workflow and review.
- [ ] Pin GitHub Actions to verified immutable commit SHAs before the first production release.
- [ ] Create the labels referenced by issue templates (`needs-review`, `bug`, and `question`).
- [ ] Enable private vulnerability reporting or document an alternate private contact route.
- [ ] Decide whether the current NPSL is intentional for a documentation/catalog repository.
- [ ] Review `LICENSE.PRESERVE.md` and add a separate content license only after legal/ownership review.
- [ ] Run `make check` locally.
- [ ] Check external URLs manually and review any link-check failures.

## Catalog quality
- [ ] Add resources only after relevance and quality review.
- [ ] Record canonical upstream project URL, not link aggregators where possible.
- [ ] Verify upstream license and do not infer a license from a badge or repository name.
- [ ] Add a factual, one-sentence description ending with a period.
- [ ] Assign risk level and authorization requirements for operational resources.
- [ ] Keep `maintenance.status` separate from `verification.status`.
- [ ] Remove duplicates and document renamed/moved resources.

## Documentation
- [ ] Have an Nmap-experienced reviewer verify scan terminology and NSE category descriptions.
- [ ] Test local-only command examples on a controlled machine.
- [ ] Add examples only when output is synthetic, anonymized, or explicitly consented.
- [ ] Review all guides for clear authorization language.

## Release
- [ ] Choose release version and date.
- [ ] Update `CHANGELOG.md`.
- [ ] Confirm README generator output is committed.
- [ ] Tag release only after all checks pass.
- [ ] Add GitHub release notes and announce contribution guidelines.

## Future website / CLI distribution
- [ ] Confirm demand before adding a separate website.
- [ ] Keep website data generated from the YAML catalog.
- [ ] Review package publishing permissions and trusted publishing before releasing to PyPI.
