---
name: LIS — SB 1 (136th GA) bill text, As Enrolled
description: The As Enrolled text of SB 1 (136th GA), from the Legislative Information System API.
type: document
retrieved: 2026-11-04
ttl_days: 3650
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb1/05_EN/pdf/
artifacts:
  - sha256: c0ec7e99f205884964826dbb93f40f11f7c2372ae2711bb9481725fae4a60bb4
    bytes: 244710
    media_type: application/pdf
    retrieved: 2026-11-04
    from: 0
---

The enrolled act, "(Substitute Senate Bill Number 1)", in act format. Read on retrieval from the PDF via `pdftotext -layout`, and word-diffed against its neighbours in the chain. `pdftotext` loses strike-through and underline, so amendments to existing sections are read as text, not as marked changes. No LSC draft number is printed.

## What it establishes, against As Passed by House

No substantive change was found. The word diff shows act formatting, hyphenation and
spacing differences, and two dropped tokens ("2005", "34") inside existing-law passages.
Those are most likely strike-through text rendered differently [inference].
