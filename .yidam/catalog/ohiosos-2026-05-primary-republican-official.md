---
name: Ohio Secretary of State — summary-level official results, 2026 Republican primary (May 5, 2026)
description: Ohio Secretary of State official canvass, Republican ballot, May 5, 2026 primary — county and statewide totals for every Republican contest, including Treasurer of State (Edwards 412,114; Roegner 364,556).
type: dataset
retrieved: 2026-11-04
ttl_days: 3650
location:
  - kind: url
    value: https://publicfiles.ohiosos.gov/election-results/past-elections/2026/Primary+Special%20Election%20-%20May%205,%202026/group1/summary-level-official-results-2026-primary---republican.xlsx
artifacts:
  - sha256: 7a92b7fab7d8d0d24b400c6c6f977242a9568874f0c25073a250c086458b8eec
    bytes: 240430
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-11-04
    from: 0
---

## What it establishes

The Secretary of State's "May 5, 2026 Primary/Special Election Official Canvass", Republican ballot. It is a spreadsheet with a contents sheet and sheets by office class: Master, Statewide Offices, Justice of the Supreme Court, U.S. Congress, Judge of Court of Appeals, State Central Committee, and General Assembly. Each sheet has one row per county, plus a Total row and a Percentage row.
- **Statewide totals:** 7,896,681 registered voters and 1,791,152 ballots counted (Total row).
- **Treasurer of State:** Jay Edwards (R) 412,114 (0.5306) and Kristina D. Roegner (R) 364,556 (0.4694). No other candidate is listed.
- **General Assembly sheet** (Total and Percentage rows):
  - State Representative, 88th District: Gary Click 6,884 (0.52278), Eric Watson 6,284 (0.47722).
  - State Representative, 61st District: Andrew O. Brenner 6,027 (0.42955), Shawn Stevens 8,004 (0.57045).
  - State Senator, 19th District: Beth Lear 17,042 (0.48160), Ryan Rivers 18,344 (0.51840).
- Read on 2026-11-04 with a standard-library XML parse of the workbook. On the Statewide Offices sheet the Total row equals the sum of the 88 county rows.

## What it does not establish

- The Democratic or other parties' ballots. Those are separate files.
- General Assembly contests other than HD 88, HD 61 and SD 19. The sheet holds them but they were not read.
