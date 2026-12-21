---
name: "LIS actions list, S.B. 278 (136th GA)"
description: "The LIS actions list for SB 278 (136th GA), read 2026-12-11, 2026-12-17 and 2026-12-21: the House passed it 61-33 on 2026-11-18 and the Senate concurred the same night, 23-8; the Senate records receipt of the veto, dated 2026-12-11; by the last read the Senate's 23-9 override and the House's failed 59-36 vote, both on the legislative day of 2026-12-16."
type: dataset
retrieved: 2026-12-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb278/actions/
artifacts:
  - sha256: a908a1d668a4ca9bb60046513974300fb7889a6a0437094dc6adbf7b46c18d03
    bytes: 8577
    media_type: application/json
    retrieved: 2026-12-11
    from: 0
  - sha256: 6de74b6067416c7f5f86e41271be9505c83563212fee1ec6742fc3a7608e63b5
    bytes: 9057
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
  - sha256: 38382f3099693df8ec9c6a215f852bf152106760d88092300a149254b2c14ba2
    bytes: 15585
    media_type: application/json
    retrieved: 2026-12-21
    from: 0
---

The LIS actions list for S.B. 278 (136th GA), read 2026-12-11, with roll calls.

## What it establishes

- **House passage, 2026-11-18,** at 8:34 p.m. by the action's timestamp, 61 yeas to 33
  nays, the same day House Judiciary reported the substitute 8–4.
- **Senate concurrence in House amendments, 2026-11-18,** at 10:06 p.m., 23 yeas to 8
  nays. The sponsor, Sen. Terry Johnson, voted yea. Every nay is a Democrat and every yea
  a Republican [inference], since party is not in the roll call.

## What it does not establish

- **Presentment.** The list records none; the [API record](lis-136-sb278-api-record.md)
  dates it 2026-12-01.
- **The veto.** No action after November 18 is listed as of the 2026-12-11 read.

## Currency

Current as of 2026-12-11. A 30-day TTL applies while the 136th sits.

## The 2026-12-17 read

One action is new, at the head of the list: **Veto receipt**, Senate, `date` 2026-12-11,
filed under session day `day198_s_20261215` and stamped 2026-12-14 18:20 EST. This is the
legislature's own record of the veto, which the press reported on December 11. No override
vote is listed. The press reports the Senate overrode 22-9 on December 16 and the House
failed, 59-36, later that night ([WSYX](wsyx-2026-12-16-sb278-senate-override.md),
[Statehouse News Bureau](statenews-2026-12-17-sb278-override-fails.md)). LIS had posted
neither by this read.

## The 2026-12-21 read

Three actions are new, each with its roll call:

- **Passed notwithstanding objections of the Governor,** Senate, session day
  `day199_s_20261216`, stamped 2026-12-17 00:32: 23 yeas, 9 nays. Every nay is one of the
  Senate's Democrats [inference — party from the legislator nodes].
- **Objection of the Governor sustained,** House, session day `day186_h_20261216`: 59 yeas,
  36 nays. It is listed twice, under two journal entries (`govern_855_24989`, stamped
  2026-12-17 23:40, and `govern_859_24696`, stamped 18:21), with the same yea and nay lists.
  It is one vote recorded twice [inference], since the House sat once that night and the
  tallies match the press.

Against the House's November 18 passage, 61–33, the override roll call shows:

- **No member switched from yea to nay, or from nay to yea.**
- **Three who voted yea on November 18 did not vote:** Callender, Hutson and Rogers.
- **Five who did not vote on November 18 did:** Mathews (Ty) yea; Abrams, Ghanbari,
  Oelslager and Jarrells nay.
- **Four Republicans voted nay:** Abrams, Ghanbari, Oelslager and White (Andrea) [verified
  — party from the legislator nodes]. White had voted nay on November 18 as well.
