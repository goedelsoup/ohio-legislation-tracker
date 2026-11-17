---
name: "LIS API actions, S.B. 214 (136th GA)"
description: "The LIS actions list for SB 214, read 2026-11-17: nine actions from introduction on 2025-06-03 to Senate concurrence in House amendments, 21–9, on 2026-11-10, with the roll call for each vote."
type: dataset
retrieved: 2026-11-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb214/actions/
artifacts:
  - sha256: e097acc597b57998d7a3e5f1e6daae27d3984aaebe12795366887d74240aa0a4
    bytes: 8619
    media_type: application/json
    retrieved: 2026-11-17
    from: 0
---

The LIS API actions list for S.B. 214 (136th GA), read 2026-11-17.

## What it establishes

| Date | Chamber | Action | Committee | Result |
|---|---|---|---|---|
| 2025-06-03 | Senate | Introduced | | |
| 2025-06-04 | Senate | Refer to Committee | Government Oversight and Reform | |
| 2026-03-11 | Senate | Reported | Armed Services, Veterans Affairs and Public Safety | 5–0 |
| 2026-03-25 | Senate | Passed | | 31–1 |
| 2026-03-30 | House | Introduced | | |
| 2026-05-13 | House | Refer to Committee | Veterans and Military Development | |
| 2026-11-10 | House | Reported – Substitute | Public Safety | 9–2 |
| 2026-11-10 | House | Passed | | 69–27 |
| 2026-11-10 | Senate | Concurred in House amendments | | 21–9 |

Each vote carries yea and nay lists of member identifiers. These are the roll calls the
`legislative-action` nodes cite.

## What it does not establish

- **Re-referrals.** In both chambers the referral committee differs from the reporting
  committee. The list records no re-referral. The
  [status page](ohiohouse-136-sb214-status.md) names the reporting committee as the referral
  committee in both chambers. Which is right needs the journals.
- **Governor's action.** No action is recorded after concurrence.

## Currency

A 30-day TTL applies while the 136th sits. The governor's action, due within ten days of
presentment (excluding Sundays), is the next event.
