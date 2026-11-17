---
name: "LIS API committee meetings, S.B. 71 (136th GA)"
description: "LIS committee-meeting list for SB 71: empty on 2026-11-04; on 2026-11-17 it lists one Senate Health meeting, chaired by Stephen A. Huffman, on 2026-11-10 — the bill's 1st hearing."
type: dataset
retrieved: 2026-11-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb71/meetings/
artifacts:
  - sha256: 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
    bytes: 2
    media_type: application/json
    retrieved: 2026-11-04
    from: 0
  - sha256: ce9960ec273a51b74ffcceb17deb431dea50fe643c3474b9afca2515c8c57b3c
    bytes: 509
    media_type: application/json
    retrieved: 2026-11-17
    from: 0
---

The LIS API meetings list for S.B. 71 (136th GA), held in two versions.

- **2026-11-04.** An empty list: no committee meeting recorded for the bill.
- **2026-11-17.** One Senate Health meeting, chaired by Stephen A. Huffman, on 2026-11-10,
  not canceled. The per-meeting record lists it as the 1st hearing
  ([Nov. 10](lis-136-sb71-meeting-s-health-2026-11-10.md)).

The meeting was already past when this was read; the list had not been re-read between
November 4 and November 17. A listed meeting is not proof that it was held or that the bill was taken up, and the
list says nothing about testimony or votes. The TTL was 3650 days while the list was empty,
which would not have flagged a re-read; it is now 30.
