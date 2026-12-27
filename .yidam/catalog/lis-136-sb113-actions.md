---
name: "LIS API actions, S.B. 113 (136th GA)"
description: "The LIS actions list for SB 113: from introduction on 2025-02-25 to Senate passage as amended, 21–10, on 2026-11-18, with the roll call for each vote; then House introduction on 2026-11-24 and referral to House Education on 2026-12-02 (read 2026-12-03); by the 2026-12-21 read, the House committee's 9–3 report and 56–40 passage and the Senate's 22–10 concurrence, all on the legislative day of 2026-12-16."
type: dataset
retrieved: 2026-12-27
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb113/actions/
artifacts:
  - sha256: 1bf576f285154e26185ee94306c7801ffa698a4024a1d93ab547541f0202300c
    bytes: 2911
    media_type: application/json
    retrieved: 2026-11-19
    from: 0
  - sha256: 5532a2cc0011351c1c845c1f615de08dc0ca7da9dc2a48f9066fcddca6fda73d
    bytes: 3363
    media_type: application/json
    retrieved: 2026-11-26
    from: 0
  - sha256: 77b142a7f19306695141abefc1603667cfe6c5c88a45bba7e00e4439403f5022
    bytes: 3884
    media_type: application/json
    retrieved: 2026-12-03
    from: 0
  - sha256: 1545fbb686137fab6b1d31c394a127185dcc44d52d9ba3533a422da0145ffc12
    bytes: 8575
    media_type: application/json
    retrieved: 2026-12-21
    from: 0
---

The LIS API actions list for S.B. 113 (136th GA), read 2026-11-19.

## What it establishes

| Date | Chamber | Action | Committee | Result |
|---|---|---|---|---|
| 2025-02-25 | Senate | Introduced | | |
| 2025-02-26 | Senate | Refer to Committee | Education | |
| 2026-11-18 | Senate | Reported – Substitute | Education | 5–2 |
| 2026-11-18 | Senate | Passed – Amended | | 21–10 |
| 2026-11-24 | House | Introduced | | |
| 2026-12-02 | House | Refer to Committee | Education | |

- **The committee vote** (recorded 19:10 EST): yeas Brenner, Blessing, Cutrona, Huffman
  (Stephen) and Koehler; nays Ingram and Smith (Kent).
- **The floor vote** (recorded 22:10 EST, session day `day190_s_20261118`): 21 yeas, all
  Republicans. The 10 nays are eight Democrats (Antonio, Blackshear, Craig, DeMora, Ingram,
  Liston, Smith, Weinstein) and two Republicans, Blessing and Patton.

Each vote carries yea and nay lists of member identifiers (`sen_brenner_andrew_1`). These
are the roll calls the `legislative-action` nodes cite. The floor action carries
`amended: true`, and the version records name an As Passed by the Senate text.

## What it does not establish

- **Hearings.** The actions list records no hearing. The four hearings are in the meetings
  record.
- **House action beyond referral.** The 2026-12-03 read adds the referral to House
  Education, filed under House session day 182 (`day182_h_20261202`). No House hearing,
  report or vote is recorded.
- **Who is absent.** Thirty-one of the Senate's 33 members voted. The list does not say
  who did not.

## Currency

A 30-day TTL applies while the 136th sits. A House Education hearing is the next event.

## The 2026-12-21 read

Three actions are new, each with its roll call, and all three are filed under the legislative
day of December 16 (House `day186_h_20261216`, Senate `day199_s_20261216`):

| Stamped | Chamber | Action | Committee | Result |
|---|---|---|---|---|
| 2026-12-16 21:05 | House | Reported – Substitute | Education | 9–3 |
| 2026-12-17 00:08 | House | Passed | | 56–40 |
| 2026-12-17 23:26 | Senate | Concurred in House amendments | | 22–10 |

- **The committee vote:** yeas Arthur, Odioso, Bird, Click, Dean, Manning (Gayle), Newman,
  Ritter and Thomas (Jim); nays Brennan, Piccolantonio and Robinson.
- **The House floor vote:** 56 yeas, 40 nays. Brennan is among the nays.
- **The concurrence:** 22 yeas, 10 nays. The nays are the eight Democrats who voted no on
  November 18, Hicks-Hudson, and the Republican Blessing. Patton, a nay on
  November 18, voted yea.

The stamps are when LIS wrote each entry, not when the vote was taken: the concurrence's
stamp falls a day after the Statehouse News Bureau reported it.

## What it still does not establish

- **When House Education voted.** LIS files the report under the House's December 16 session
  day, the day the report reached the floor. Whether the committee voted at its December 15
  meeting or on December 16 is not in this list.
- **Presentment or the governor's action.** Neither is listed.

## December 27, 2026

Bytes unchanged since December 21. The newest journal action is concurrence. Presentment is a field on the enrolled record.
