---
name: "LIS API record, S.B. 365 (136th GA)"
description: "The LIS JSON record for SB 365 (136th GA), read 2026-12-11: six versions from As Introduced to As Enrolled; the enrolled version carries a to-governor date of 2026-12-01, with no signed date and no effective date."
type: dataset
retrieved: 2026-12-11
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb365/
artifacts:
  - sha256: 24ab0233d3bf6a001b21f9bc435cda2d929f72f06f020e09bc70db37fd083c5c
    bytes: 43264
    media_type: application/json
    retrieved: 2026-12-11
    from: 0
---

The LIS API record for S.B. 365 (136th GA), read 2026-12-11. It is a list of the bill's
versions, each with its own dates.

## What it establishes

- **Six versions,** from As Introduced to As Enrolled.
- **No concurrence date.** The bill passed the second chamber unamended, so `concurrence_date` is null.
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
