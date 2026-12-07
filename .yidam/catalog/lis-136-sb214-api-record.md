---
name: "LIS API record, S.B. 214 (136th GA)"
description: "The LIS JSON record for SB 214 (136th GA), read 2026-11-17, 2026-11-23, 2026-11-30 and 2026-12-07: six versions from As Introduced to As Enrolled, sponsor Kyle Koehler (SD10, R), 70 cosponsors; the enrolled long title amends RC 1533.04, 2923.11, 2923.12 and 2923.17. The 2026-11-23 read gives the enrolled version a to-governor date of 2026-11-17; the 2026-11-30 read adds a governor-signed date of 2026-11-24 and still no effective date; the 2026-12-07 read adds an effective date of 2027-02-23."
type: dataset
retrieved: 2026-11-17
ttl_days: 30
location:
  - kind: url
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb214/
artifacts:
  - sha256: e86bf72cfd346c3ef4441e18f18db7a5c6c3bd18a541f0579b1adb76061429a5
    bytes: 47296
    media_type: application/json
    retrieved: 2026-11-17
    from: 0
  - sha256: bd0f3542aebfd9eec9b6259e74fe70ddb84ca5461e0864d600bce043a3f5b261
    bytes: 47328
    media_type: application/json
    retrieved: 2026-11-23
    from: 0
  - sha256: a1ad2a43ae88f1767938993b51cb0ae68f21dab44d5bcc4b7454658231beb68a
    bytes: 47336
    media_type: application/json
    retrieved: 2026-11-30
    from: 0
  - sha256: 68504768dd8334d191a769ac3fb920d80a7d5c26dc698bd46bdd36e00ecbd3a5
    bytes: 47344
    media_type: application/json
    retrieved: 2026-12-07
    from: 0
---

The LIS API record for S.B. 214 (136th GA), read 2026-11-17 and re-read 2026-11-23 and
2026-11-30.

## What it establishes

- **Six versions:** 00 As Introduced; 01 As Reported by the Senate Armed Services, Veterans
  Affairs and Public Safety Committee; 02 As Passed by the Senate; 03 As Reported by the House
  Public Safety Committee; 04 As Passed by the House; 05 As Enrolled. Every version carries
  the short title "Remove firearm mufflers, suppressors as dangerous ordnance".
- **Sponsor:** Kyle Koehler (Senate District 10, Republican), alone.
- **Cosponsors:** 70, all listed in the record. Senate cosponsors include Brenner, Chavez,
  Cirino, Cutrona, Gavarone, Terry Johnson, Lang, Manning, O'Brien, Reynolds, Roegner,
  Romanchuk, Schaffer, Timken, Wilkin and Wilson. House cosponsors include Abrams, Click,
  Melanie Miller, Plummer, Stephens, Stewart and Williams.
- **Enrolled long title:** "To amend sections 1533.04, 2923.11, 2923.12, and 2923.17 of the
  Revised Code to remove firearm mufflers and suppressors and sawed-off firearms from the
  classification of dangerous ordnance."
- **When the sawed-off change entered.** Versions 00 to 02 (through Senate passage) carry
  the title "to amend sections 1533.04, 2923.11, and 2923.17 ... to remove firearm mufflers
  and suppressors from the classification of dangerous ordnance." From 03, As Reported by the
  House Public Safety Committee, 2923.12 is added and "and sawed-off firearms" follows
  "suppressors". The House committee's substitute made the sawed-off change.
- **Subjects:** Crimes, Corrections, and Law Enforcement (Crime and Punishment; Firearms) and
  Environment and Natural Resources (Hunting and Fishing).
- **Sent to the governor 2026-11-17 (the 2026-11-23 read).** The As Enrolled version carries
  `to_governor_date: 2026-11-17`. `governor_signed_date` and `effective_date` are both null.
  Compared field by field with the 2026-11-17 read, only two things changed on that version:
  `to_governor_date` went from absent to 2026-11-17, and `revno` went from 1372795 to
  1385814. LIS wrote the date after the first read, and it names the day of that read.

- **Signed by the governor 2026-11-24 (the 2026-11-30 read).** The As Enrolled version now
  carries `governor_signed_date: 2026-11-24`. `effective_date` is still null and
  `effective_date_notes` is empty. `revno` on that version went from 1385814 to 1406758.
  The 2026-11-26 re-read was byte for byte the 2026-11-23 one, so LIS wrote the signature
  between November 26 and November 30, two to six days after the date it names.

- **Effective 2027-02-23 (the 2026-12-07 read).** The As Enrolled version now carries
  `effective_date: 2027-02-23`; `effective_date_notes` is still empty. `revno` on that
  version went from 1406758 to 1467413. The other three dates on it are unchanged:
  concurrence 2026-11-10, to-governor 2026-11-17, signed 2026-11-24. February 23, 2027 is
  the 91st day after the signing date.

## What it does not establish

- **What the effective date is counted from.** The record gives the date alone.
- **When the act was filed with the Secretary of State.** The record has no field for it.
- **How presentment or signing was made.** The record gives two dates and nothing else.

## Currency

Current as of 2026-12-07. With an effective date posted, no further change is expected. A 30-day TTL applies while
the 136th sits.
