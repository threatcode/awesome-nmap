# Deprecation and removal policy

The catalog aims to stay accurate, relevant, and honest. Entries are removed or
downgraded only with recorded evidence and review, not because of a single
automated signal. This policy applies to entries in `catalog/*.yaml`, the
generated README, and the generated documentation pages.

## Signals

A maintainer or contributor may open a `needs-review` issue when any of the
following is observed:

- The canonical URL returns 404/410 or is consistently unreachable.
- The upstream project moved or was renamed, leaving a stale URL or name.
- The upstream is archived or no longer maintained.
- The entry duplicates another entry or no longer fits the project scope.
- The description, verification state, risk, or license metadata is inaccurate.
- The upstream publishes malicious content, has a security incident, or raises
  a licensing or rights concern.

## Review process

1. Record evidence in the issue: entry ID, URL, dates, observed responses, and
   the upstream source for any rename, archive, or license claim. A scheduled
   link-check report is advisory; rate limits, redirects, and transient outages
   are not proof that a resource is gone.
2. Confirm the finding with a second check at a later time before removing an
   entry for unreachability alone. Do not mark a resource safe or verified
   based on a category label or a badge.
3. Prefer the least disruptive honest change:
   - Update `url` to the canonical upstream address when a resource moved, and
     keep the existing stable `id`.
   - Set `maintenance.status: archived` for an inactive but still useful
     upstream, and keep the entry with that honest status.
   - Set `verification.status: unreachable` or `manual_review` with a fresh
     `checked_on` date when availability is uncertain; recheck later.
   - Remove the entry only when the resource is gone, out of scope, duplicative,
     inaccurate beyond correction, or unsafe to recommend.
4. Security, legal, or licensing concerns may justify immediate removal without
   the waiting period. Document the reason and evidence in the same way.

## Removal

- Open a pull request that deletes the YAML object, updates `CHANGELOG.md` under
  `[Unreleased]` with the entry ID, name, URL, and reason, and regenerates the
  README with `awesome-nmap generate`. Run `make check` before merging.
- Do not reuse a removed entry's `id` for an unrelated resource. If the same
  resource returns, restore it deliberately and record why.
- Linking to a removed resource never implied redistribution rights or license
  compatibility; removal does not change the terms of any third-party project.
- Review stale and unreachable items monthly using `awesome-nmap check-links`,
  `awesome-nmap duplicates`, and `awesome-nmap audit metadata`. Those reports
  are inputs to review, not automatic removal triggers.
