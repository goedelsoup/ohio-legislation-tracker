---
name: "LIS API actions, H.B. 249 (136th GA)"
description: "The LIS actions list for HB 249, read 2026-12-03: on December 2, 2026 Senate Judiciary reported a substitute 5–2, the Senate passed it 21–9, and the House concurred in the Senate amendments 63–33, with the roll call for each vote."
type: dataset
retrieved: 2026-12-03
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb249/actions/
artifacts:
  - sha256: 46fe94e0ce6526c9e39e160f3ef5e585e1ad6c9d251841315b420f8fcfa8075d
    bytes: 9867
    media_type: application/json
    retrieved: 2026-12-03
    from: 0
---

The LIS API actions list for H.B. 249 (136th GA), read 2026-12-03. This entry records the
three actions of December 2, 2026, the last three in the list. The earlier House actions are
in the House status entries already catalogued.

## What it establishes

| Date | Chamber | Action | Committee | Result |
|---|---|---|---|---|
| 2026-12-02 | Senate | Reported – Substitute | Judiciary | 5–2 |
| 2026-12-02 | Senate | Passed | | 21–9 |
| 2026-12-02 | House | Concurred in Senate amendments | | 63–33 |

- **The committee vote** (recorded 19:01 EST, motion "Favorable Passage"): yeas Gavarone,
  Reynolds, Blessing, Cutrona and Timken; nays Smith (Kent) and Hicks-Hudson.
- **The Senate floor vote** (recorded 22:01 EST, session day `day194_s_20261202`): 21 yeas,
  all Republicans. The 9 nays are eight Democrats (Antonio, Blackshear, Craig, DeMora,
  Hicks-Hudson, Ingram, Liston, Smith) and one Republican, Blessing, who had voted to report
  the bill that evening.
- **The House concurrence** (recorded 23:52 EST, session day `day182_h_20261202`): 63 yeas
  and 33 nays. The nays include three Republicans: Callender, Manning and Andrea White.

Each vote carries yea and nay lists of member identifiers. These are the roll calls the
`legislative-action` nodes cite.

## What it does not establish

- **The governor.** No presentment, signature or veto is recorded. The bill record read the
  same day carries no signing or effective date.
- **What the substitute changed.** That is in the enrolled text.
- **Who is absent.** Thirty of 33 senators and 96 of 99 representatives voted. The list
  does not say who did not.

## Currency

A 30-day TTL applies while the 136th sits. Presentment and the governor's action are the
next events.
