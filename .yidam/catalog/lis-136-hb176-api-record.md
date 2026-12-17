---
name: "LIS API record, H.B. 176 (136th GA)"
description: "The LIS measure record for HB 176, read 2026-12-17: five text versions ending in 04_PS (As Passed by the Senate), no concurrence, signature or effective date, and no LSC analysis or fiscal note of the Senate-passed version."
type: dataset
retrieved: 2026-12-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb176/
artifacts:
  - sha256: 2c665c7afa39a2a79bbf554aa9bafaef545c5a7d1582dc3488ba79c8ff83bab4
    bytes: 36005
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
---

The LIS measure record for H.B. 176 (136th GA), read 2026-12-17 from the stored artifact, and
re-fetched later the same day with no change.

## What it establishes

- **Five text versions**: `00_IN` As Introduced; `01_RH` As Reported by the House Government
  Oversight Committee (a substitute); `02_PH` As Passed by the House; `03_RS` As Reported by
  the Senate General Government Committee; `04_PS` As Passed by the Senate. The last is
  [the current text](lis-136-hb176-04-ps.md).
- **No concurrence, signature or effective date**: `concurrence_date`,
  `governor_signed_date` and `effective_date` are all empty.
- **Short title** is still "Establish a universal regulatory sandbox program", which describes
  the first four versions and under-describes the fifth.
- **Local impact statement**: "No - No local cost". That determination predates the Senate
  floor amendment.
- **Attachments by version**, checked by request on 2026-12-17: an LSC analysis and fiscal note
  exist for `02_PH`; a fiscal note exists for `03_RS`; the `03_RS` analysis and both `04_PS`
  documents return 404.

## What it does not establish

Anything about the data-center provisions beyond the fact that the version carrying them
exists. LSC has published no analysis or fiscal note of that version.

## Currency

A 30-day TTL. The 136th General Assembly ends with the year; a bill not concurred in dies
with it.
