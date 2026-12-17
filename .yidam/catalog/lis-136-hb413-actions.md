---
name: "LIS API actions, H.B. 413 (136th GA)"
description: "The LIS actions list for HB 413, read 2026-12-17: House passage 91–5 on May 20, 2026; Senate Finance reported a substitute 10–3 on December 16; the Senate passed it 21–11 at 01:20 on December 17, with the roll call for each. No concurrence is recorded."
type: dataset
retrieved: 2026-12-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb413/actions/
artifacts:
  - sha256: 917a8f56a84935f10efad1e011085b192750852f4e278aa3f0161bfe0d84a7c6
    bytes: 9748
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
---

The LIS API actions list for H.B. 413 (136th GA), read 2026-12-17: ten actions.

## What it establishes

| Date | Chamber | Action | Committee | Result |
|---|---|---|---|---|
| 2025-08-13 | House | Introduced | | |
| 2025-09-12 | House | Referred | Transportation, by `cmte_name` | |
| 2026-03-17 | House | Reported – Amended, re-referred | Technology and Innovation | 8–4 |
| 2026-03-18 | House | Reported, re-referred | Rules and Reference | 11–0 |
| 2026-05-20 | House | Reported | Finance | 29–0 |
| 2026-05-20 | House | Passed | | 91–5 |
| 2026-05-21 | Senate | Introduced | | |
| 2026-06-02 | Senate | Referred | Finance | |
| 2026-12-16 | Senate | Reported – Substitute | Finance | 10–3 |
| 2026-12-16 | Senate | Passed | | 21–11 |

- **The Senate floor vote** is stamped 01:20 EST on December 17 and filed under session day
  `day199_s_20261216`; the legislative day is December 16. Nays: Antonio, Blackshear,
  Blessing, Craig, Cutrona, DeMora, Hicks-Hudson, Ingram, Liston, Smith and Weinstein. Two of
  the eleven, Blessing and Cutrona, are Republicans.
- **The committee vote** is stamped 20:20 EST on December 16, motion "Favorable Passage",
  `sub: true`.
- Each vote carries yea and nay lists of member identifiers.

## What it does not establish

- **House concurrence.** None is recorded. Nor is a conference committee, presentment or
  signature.
- **The first referral's committee.** The 2025-09-12 action gives `cmte_name` Transportation
  while the March 2026 report comes from Technology and Innovation; the list does not record
  a re-referral between them.

## Currency

A 30-day TTL. The 136th General Assembly ends with the year; a bill not concurred in dies
with it.
