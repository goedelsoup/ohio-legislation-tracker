---
name: "LIS API record, H.B. 249 (136th GA)"
description: "The LIS JSON record for HB 249 (136th GA), read 2026-12-07, 2026-12-17 and 2026-12-21: six versions from As Introduced to As Enrolled; the enrolled version carries a concurrence date of 2026-12-02, a to-governor date of 2026-12-03, a governor-signed date of 2026-12-15 and, by the last read, an effective date of 2027-03-16."
type: dataset
retrieved: 2026-12-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb249/
artifacts:
  - sha256: ac3b2485795084850d96ce433a821bc83eaf5d55b5850269d7d226624ff208fa
    bytes: 75005
    media_type: application/json
    retrieved: 2026-12-07
    from: 0
  - sha256: 3c3a9cae96a38253cac160ec7f1f3e4e5bc7f7f7424623f7a14d783f4a2dafd8
    bytes: 75013
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
  - sha256: 1f868d20700fb9541ceb221177758bcd369daa1414df235407df960ed9b5dbef
    bytes: 75021
    media_type: application/json
    retrieved: 2026-12-21
    from: 0
---

The LIS API record for H.B. 249 (136th GA), read 2026-12-07. It is a list of the bill's
versions, each with its own dates.

## What it establishes

- **Six versions:** IN As Introduced, RH As Reported by the House committee, PH As Passed by
  the House, RS As Reported by the Senate committee, PS As Passed by the Senate, and EN As
  Enrolled.
- **Concurrence:** versions PS and EN carry `concurrence_date: 2026-12-02`.
- **Sent to the governor 2026-12-03.** The As Enrolled version carries
  `to_governor_date: 2026-12-03`. Its `revno` is 1471074.
- **No action by the governor recorded.** `governor_signed_date` and `effective_date` are
  null on every version, and `effective_date_notes` is empty.

## What it does not establish

- **How or at what hour the bill was presented.** The record gives a date and nothing else.
- **That the governor has not acted.** LIS posted SB 214's presentment and signature days
  after the dates it gave them (see the [SB 214 record](lis-136-sb214-api-record.md)). A
  null signed date shows only that LIS had recorded none by this read.
- **A veto.** The record has no veto field among the dates read here; a veto would show on
  the [actions list](lis-136-hb249-actions.md) or in the journals.

## Currency

Current as of 2026-12-07. The record changes when the governor acts. A 30-day TTL applies
while the 136th sits.

## The 2026-12-17 read

The As Enrolled version now carries `governor_signed_date: 2026-12-15`, the tenth day of
the window, Sundays excepted, from the December 3 presentment. Its `revno` is 1489620.
`effective_date` is still null and `effective_date_notes` empty. The
[Statehouse News Bureau](statenews-2026-12-15-hb249-hb485-signed.md) reported the signing
the evening of December 15.

## The 2026-12-21 read

The As Enrolled version now carries `effective_date: 2027-03-16`, `revno` 1524905, with
`effective_date_notes` still empty. That is the ninety-first day after December 15, the day
it was signed, which fits the ninety days of Article II, Section 1c running from filing with
the Secretary of State the same day [inference — the record dates no filing].
