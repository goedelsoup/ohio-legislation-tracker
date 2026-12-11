---
name: "LIS API record, H.B. 324 (136th GA)"
description: "The LIS JSON record for HB 324 (136th GA), read 2026-12-11: six versions from As Introduced to As Enrolled; the enrolled version carries a concurrence date of 2026-11-18 and a to-governor date of 2026-12-01, with no signed date and no effective date."
type: dataset
retrieved: 2026-12-11
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb324/
artifacts:
  - sha256: 002b207f46792ebe9419f17b31aa006e3a17b8f8ffab62154e7b4bb783167c24
    bytes: 33097
    media_type: application/json
    retrieved: 2026-12-11
    from: 0
---

The LIS API record for H.B. 324 (136th GA), read 2026-12-11. It is a list of the bill's
versions, each with its own dates.

## What it establishes

- **Six versions,** from As Introduced to As Enrolled.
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
