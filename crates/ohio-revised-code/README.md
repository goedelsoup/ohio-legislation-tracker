# ohio-revised-code — connector (stub)

**Source:** codes.ohio.gov, the LSC's publication of the Ohio Revised Code. It shows only the
text in force, plus a history note naming the enacting and amending bills. Every fetch is
also pinned to a Wayback Machine capture through the vendored `archive` pack
(`.yidam/.vendor/sources/archive`). A code-change's "before" text then stays reproducible
after the section is amended again.

**Feeds:** `code-section` (number, chapter, heading, `current_as_of`, cross-references), and
catalog entries `orc-<section>`.

**Retrieval interface (planned):**
- `section(number: &str) -> CodeSection`. Returns the text, heading, effective date,
  enacting/amending bills and cited sections.
- `snapshot(number, at: Date) -> CodeSection`. Returns the archived text nearest a date, via
  the `archive` pack.
