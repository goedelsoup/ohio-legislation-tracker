---
name: "LIS API actions, H.B. 485 (136th GA)"
description: "The LIS actions list for HB 485, read 2026-12-03 and 2026-12-17: on December 2, 2026 Senate Education reported a substitute 5–2, the Senate passed it 23–9, and the House concurred in the Senate amendments 61–31, with the roll call for each vote; the later read differs only in the concurrence's stamp and revision."
type: dataset
retrieved: 2026-12-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb485/actions/
artifacts:
  - sha256: 1226d41917b0ed7f8c4d40181046693d10ad26792ce99371c2f2c8dc5e168e90
    bytes: 9665
    media_type: application/json
    retrieved: 2026-12-03
    from: 0
  - sha256: fd2b0b1b9ec4eaee23ee1133a0a26193df1d1aae1920a06beeda0c49d28db04f
    bytes: 9665
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
---

The LIS API actions list for H.B. 485 (136th GA), read 2026-12-03. This entry records the
three latest actions. The earlier House actions are in the House status entries already
catalogued.

## What it establishes

| Date | Chamber | Action | Committee | Result |
|---|---|---|---|---|
| 2026-12-02 | Senate | Reported – Substitute | Education | 5–2 |
| 2026-12-02 | Senate | Passed | | 23–9 |
| 2026-12-02 | House | Concurred in Senate amendments | | 61–31 |

- **The committee vote** (recorded 19:00 EST, motion "Favorable Passage"): yeas Brenner,
  Blessing, Cutrona, Huffman (Stephen) and Koehler; nays Ingram and Smith (Kent).
- **The Senate floor vote** (recorded 21:12 EST): 23 yeas, all Republicans; 9 nays, all
  Democrats (Antonio, Blackshear, Craig, DeMora, Hicks-Hudson, Ingram, Liston, Smith,
  Weinstein).
- **The House concurrence:** 61 yeas and 31 nays. The nays include one Republican, Manning.
  LIS stamps the action 00:53 EST on December 3, but files it under session day
  `day182_h_20261202`, and the bill record gives the concurrence date as 2026-12-02. The
  House sat past midnight; the legislative day is December 2.

Each vote carries yea and nay lists of member identifiers. These are the roll calls the
`legislative-action` nodes cite.

## What it does not establish

- **The governor.** No presentment, signature or veto is recorded, at either read.
- **A committee meeting on December 2.** The meetings list read the same day ends with the
  December 1 Senate Education meeting. The report is dated December 2 all the same.
- **Who is absent.** Thirty-two of 33 senators and 92 of 99 representatives voted. The list
  does not say who did not.

## Currency

A 30-day TTL applies while the 136th sits. Presentment and the governor's action are the
next events.

## The 2026-12-17 read

The bytes changed, but the substance did not. The concurrence action has a new `revno`,
1492818, and a new stamp, 2026-12-03 23:53 EST in place of 00:53. It is still filed under
session day `day182_h_20261202`, and the 61–31 roll call is unchanged. The list records no
signature. The [record](lis-136-hb485-api-record.md) carries it.
