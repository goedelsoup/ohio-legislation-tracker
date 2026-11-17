---
name: "LIS API committee meetings, H.B. 838 of the 136th GA"
description: "LIS committee-meeting list for HB 838: empty on 2026-11-04; on 2026-11-17 it lists one House Insurance meeting, chaired by Brian Lampton, that day — the bill's 1st hearing."
type: dataset
retrieved: 2026-11-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb838/meetings/
artifacts:
  - sha256: 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
    bytes: 2
    media_type: application/json
    retrieved: 2026-11-04
    from: 0
  - sha256: 182ee283ab8636744db8f01d1222904ca66385961c7e1e20c9577f3e64f573ce
    bytes: 512
    media_type: application/json
    retrieved: 2026-11-17
    from: 0
---

The LIS API meetings list for H.B. 838 (136th GA), held in two versions.

- **2026-11-04.** An empty list: no committee meeting recorded for the bill.
- **2026-11-17.** One House Insurance meeting, chaired by Brian Lampton, on 2026-11-17, not
  canceled. The per-meeting record lists it as the 1st hearing
  ([Nov. 17](lis-136-hb838-meeting-h-insurance-2026-11-17.md)).

The list holds scheduled meetings: a listed meeting is not proof that it was held or that
the bill was taken up, and it says nothing about testimony or votes. The TTL was 3650 days
while the list was empty, which would not have flagged a re-read; it is now 30.
