---
name: "LIS API record, S.B. 278 (136th GA)"
description: "The LIS JSON record for SB 278 (136th GA), read 2026-12-11 and 2026-12-17: six versions from As Introduced to As Enrolled; the enrolled version carries a concurrence date of 2026-11-18 and a to-governor date of 2026-12-01, with no signed date and no effective date, as a vetoed bill would."
type: dataset
retrieved: 2026-12-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb278/
artifacts:
  - sha256: 2c83b7d0206d3397f5116c25d661da4d0f65b9cdcf1f6f3aa430a60a7c5482a3
    bytes: 44550
    media_type: application/json
    retrieved: 2026-12-11
    from: 0
  - sha256: e56aa718bc3fcaf0781c040ca909afa25649f0a3f98710fd90db32cf81ce670f
    bytes: 44550
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
---

The LIS API record for S.B. 278 (136th GA), read 2026-12-11. It is a list of the bill's
versions, each with its own dates.

## What it establishes

- **Six versions,** from As Introduced to As Enrolled; the enrolled version is a
  substitute bill.
- **Concurrence:** the enrolled version carries `concurrence_date: 2026-11-18`.
- **Sent to the governor 2026-12-01.** The As Enrolled version carries
  `to_governor_date: 2026-12-01`.
- **No action by the governor recorded as of this read.** `governor_signed_date` and
  `effective_date` are null on every version.

## What it does not establish

- **That the governor has not acted.** LIS posted SB 214's signature days after the date it
  gave it (see the [SB 214 record](lis-136-sb214-api-record.md)). This read was taken on the
  afternoon the governor acted on the bill, as press reports give it.
- **A veto or a signature.** The record has no veto field; either would show later on the
  actions list or in the journals.

## Currency

Current as of 2026-12-11. The record changes when LIS posts the governor's action. A 30-day
TTL applies while the 136th sits.

## The 2026-12-17 read

The As Enrolled version has a new `revno`, 1505038. Its dates are the same:
`to_governor_date` 2026-12-01, `governor_signed_date` and `effective_date` null. The
[actions list](lis-136-sb278-actions.md), read the same day, now records the veto's
receipt. Neither file records the December 16 override votes.
