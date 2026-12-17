---
name: "LIS API record, H.B. 485 (136th GA)"
description: "The LIS JSON record for HB 485. Read 2026-12-17: the enrolled version carries a governor-signed date of 2026-12-15, still with no effective date. Read 2026-12-07: a to-governor date of 2026-12-03. Read 2026-12-03: six versions, through As Passed by the Senate and As Enrolled, concurrence dated 2026-12-02, 44 cosponsors. Read 2026-11-04: three versions, 34 cosponsors."
type: dataset
retrieved: 2026-12-17
ttl_days: 3650
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb485/
artifacts:
  - sha256: 39a5fcecc09d0ad148c0038a244517962e8c41954aab1a1ec76fdb8304b055c9
    bytes: 14408
    media_type: application/json
    retrieved: 2026-11-04
    from: 0
  - sha256: 94e73f24a8cfc06184012b50415d451b1cfc7d92c53979683d6fae227f5cf895
    bytes: 44552
    media_type: application/json
    retrieved: 2026-12-03
    from: 0
  - sha256: 2051faf5d580fdc0388db7c7a91f945ed6f17e6ff6c51620b315c198112b5f14
    bytes: 44584
    media_type: application/json
    retrieved: 2026-12-07
    from: 0
  - sha256: 60147abe543b33ec95aed012f4a3e9b34474b4fbfd045c249067fac393ac1e98
    bytes: 44592
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
---

The LIS API record for H.B. 485 (136th GA), read 2026-11-04. It has three versions: As Introduced, As Reported by the House Education Committee, and As Passed by the House. The primary sponsor is Melanie Miller (HD67, R), with 34 cosponsors. The long title amends 3301.0718, 3302.07, 3314.03, 3326.11 and 3328.24 and enacts 3313.6034 "to enact the Baby Olivia Act to require human growth and development instruction in public schools". No signing or effective date is recorded.

## The 2026-12-03 read

The record now has six versions. The three new ones are 03 As Reported by the Senate
Education Committee, 04 As Passed by the Senate and 05 As Enrolled. Versions 04 and 05 carry
`concurrence_date` 2026-12-02. The enrolled version lists 44 cosponsors. Its long title
enacts 3313.6035 where the earlier title enacted 3313.6034, drops 3328.24, and adds the
substance-use sections. `governor_signed_date` and `effective_date` are null on every
version.

## The 2026-12-07 read

The As Enrolled version now carries `to_governor_date: 2026-12-03`; the 2026-12-03 read had
none. Its `revno` is 1471075. `governor_signed_date` and `effective_date` are still null on
every version and `effective_date_notes` is empty. LIS posted SB 214's presentment and
signature days after the dates it gave them (see the
[SB 214 record](lis-136-sb214-api-record.md)), so a null signed date shows only that LIS had
recorded none by this read.

## The 2026-12-17 read

The As Enrolled version now carries `governor_signed_date: 2026-12-15`. Its `revno` is
1492819. `effective_date` is still null and `effective_date_notes` empty. The enrolled long
title enacts 3313.6035 and 3313.6036 and no 3313.6034, as the 2026-12-03 read already
showed. The [Statehouse News Bureau](statenews-2026-12-15-hb249-hb485-signed.md) reported
the signing the evening of December 15.
