---
name: "LIS legislation list, 136th General Assembly"
description: "The LIS API list of every 136th GA measure, read 2026-11-26: 2,688 measures, of which 1,558 are bills and joint resolutions (1,043 HB, 494 SB, 11 HJR, 10 SJR), each with its number, short title, sponsors and latest version label."
type: dataset
retrieved: 2026-11-26
ttl_days: 7
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/
artifacts:
  - sha256: e43c87bd11efbd3c49f64e5070901bd2460c8fcb56e8cf6b0ed0680511689e66
    bytes: 6139054
    media_type: application/json
    retrieved: 2026-11-17
    from: 0
  - sha256: 618d80b68cb8a285a57a522dcdd311eb4313dfc322a2dd8767fc18992faa42d1
    bytes: 6162946
    media_type: application/json
    retrieved: 2026-11-19
    from: 0
  - sha256: 860557f9ae3c16c0df5abef68fc3a7e60285034be00bd34471283ae76a8a41db
    bytes: 6168897
    media_type: application/json
    retrieved: 2026-11-26
    from: 0
  - sha256: d433a6396b8ca335c2f7c91a34d19d40f3c5ccde164523708dd0c5322fda5318
    bytes: 6242383
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
  - sha256: e626beb9b3dedacf505cbcb3b372f9b89a7fc3ffacd3f0c8c8fab6f1c6e32011
    bytes: 6270981
    media_type: application/json
    retrieved: 2026-12-23
    from: 0
---

The LIS API list endpoint for the 136th General Assembly, read 2026-11-26. It is one JSON
array, not paginated. This is the universe that
[coverage-scope-2026-11](../decisions/coverage-scope-2026-11.yml) measures complete coverage
against. The fetcher reads it and keeps the bills and joint resolutions; the
[measure-records bundle](lis-136-measure-records.md) it writes is what the `yidam due`
coverage clock reads. That clock reads the bundle and not this list
([coverage-clock-2026-11](../decisions/coverage-clock-2026-11.yml)).

## What it establishes

- **2,688 measures:**

  | Type | Count |
  |---|---|
  | House Bills | 1,043 |
  | Senate Bills | 494 |
  | House joint resolutions | 11 |
  | Senate joint resolutions | 10 |
  | House concurrent resolutions | 50 |
  | Senate concurrent resolutions | 22 |
  | House resolutions | 580 |
  | Senate resolutions | 478 |

  Bills and joint resolutions together number 1,558. The first read, on 2026-11-17, counted
  2,659 measures and 1,555 bills and joint resolutions.
- **Per measure:** number (`hb1`), display name, chamber, short title, the label of its
  latest version (for example "As Introduced" or "As Enrolled"), sponsors with LIS member
  identifiers and party, and links to its record, meetings and amendments.
- **Numbering:** Senate Bills run 1 to 494 without a gap. House Bills run to 1044 with one
  number absent, HB 886 [verified]. Why it is absent is [open].
- **Latest versions:** 63 bills and joint resolutions carry "As Enrolled" as their latest
  version label.

## What it does not establish

- **Stage.** A version label is not a lifecycle stage. "As Enrolled" does not say whether
  the governor signed, vetoed or has yet to act, and "As Introduced" does not say whether a
  bill has been referred or heard. A covered bill's `stage` still needs its actions or status
  [inference].
- **Introduction dates, cosponsors or actions.** These are in each measure's own record.

## Currency

New measures are introduced weekly while the assembly sits. A 7-day TTL applies, per the
coverage decision.
