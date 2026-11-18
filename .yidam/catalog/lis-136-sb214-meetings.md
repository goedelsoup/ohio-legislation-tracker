---
name: "LIS API committee meetings, S.B. 214 (136th GA)"
description: "The LIS meetings list for SB 214, read 2026-11-17: four Senate Armed Services, Veterans Affairs and Public Safety meetings (2025-06-11 to 2026-03-04) and three House Public Safety meetings (2026-06-02 to 2026-11-10), none canceled."
type: dataset
retrieved: 2026-11-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb214/meetings/
artifacts:
  - sha256: f9a1b1b4ccd1b35efe143510784e9c533d1bd5a77789234032b55f22626b6c82
    bytes: 3898
    media_type: application/json
    retrieved: 2026-11-17
    from: 0
---

The LIS API meetings list for S.B. 214 (136th GA), read 2026-11-17.

## What it establishes

- **Senate Armed Services, Veterans Affairs and Public Safety**, chaired by Terry Johnson:
  2025-06-11, 2025-06-25, 2026-02-18 and 2026-03-04.
- **House Public Safety**, chaired by Cindy Abrams: 2026-06-02, 2026-06-09 and 2026-11-10.
- None is marked canceled.

## What it does not establish

- **Hearing numbers, testimony or who testified.** Each meeting's agenda and testimony are
  separate records, not read into this entry.
- **Anything about the Senate Government Oversight and Reform or House Veterans and
  Military Development committees.** An earlier reading took them for referral committees
  from the `cmte_name` field of the [actions list](lis-136-sb214-actions.md). That field does
  not name the acting committee; the referral committees are the two listed above.

## Currency

A 30-day TTL applies while the 136th sits.
