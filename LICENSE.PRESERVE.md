# License preservation notice

The project now licenses its own code, documentation, and catalog data under the
**MIT License** (see [LICENSE](LICENSE)). This file is retained as guidance for
handling third-party and upstream content referenced by the catalog.

**Rules for contributors and maintainers:**

1. Do not copy Nmap source code, Nmap data files, Nmap NSE scripts, or other
   third-party content into this repository merely because a link appears in
   the catalog. Catalog entries link to upstream resources; they do not
   redistribute them.
2. A link to a resource does not grant permission to redistribute it. Record
   third-party license information only after checking the upstream license,
   and leave `upstream.license` as `null` when verification is not possible.
3. Do not imply that a recorded upstream license is compatible with this
   project's MIT license; compatibility depends on each upstream's terms.
4. If a separate content license is ever desired for the curated list text,
   obtain appropriate ownership review and add a clearly scoped
   `LICENSE-CONTENT` file or notice.

Reference for the Nmap project's own license: <https://nmap.org/npsl/>.
