---
name: "LIS API meeting record, House Education, 2026-12-15, S.B. 113 (136th GA)"
description: "LIS meeting record, read 2026-12-14: House Education, chaired by Sarah Fowler Arthur, meets December 15, 2026, at 3:30 p.m. in Room 121, with SB 113 (As Passed by the Senate) first on the agenda for its 2nd House hearing."
type: dataset
retrieved: 2026-12-14
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb113/meetings/cmte_h_education_1_2026-12-15-0215_1609/
artifacts:
  - sha256: 99b43437f933fea0c3fcadbc19343b08bd0641e1ba67ef6fd6dada5ba614e74e
    bytes: 1040
    media_type: application/json
    retrieved: 2026-12-14
    from: 0
---

The LIS API record for one House Education meeting, read 2026-12-14, the day before the
meeting.

## What it establishes

- **The meeting:** December 15, 2026, 3:30 p.m., Room 121, chaired by Sarah Fowler Arthur,
  not canceled.
- **SB 113 on the agenda:** item 0, the first, status "2nd Hearing". The linked text is
  version 02_PS, As Passed by the Senate.
- **No testimony filed yet.** The record's testimony link, read the same day, returns an
  empty list.
- **The December 8 testimony list, re-read the same day,** still holds one witness,
  "Senator Brenner", Ohio Senate, stance "Sponsor", not written-only. Its submission date
  now reads December 8, 2026; the [December 8 record](lis-136-sb113-meeting-h-education-2026-12-08.md),
  read December 7, gave December 7. The December 8 meeting record itself is byte-identical
  to that read.

## What it does not establish

- **Whether the December 8 meeting was held.** A "2nd Hearing" listing implies a first, and
  does not record it. No minutes are catalogued.
- **Whether the December 15 meeting will be held,** or whether a vote is taken. The
  [committee notice](lis-136-house-education-notice-2026-12-15.md) carries the vote and
  testimony notations.
- **Who will testify.** The list was read before the filing deadline.

## Currency

The record can change before or after the meeting. A 30-day TTL applies.
