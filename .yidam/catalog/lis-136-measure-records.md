---
name: "LIS measure records and actions, 136th General Assembly bills and joint resolutions"
description: "Every 136th GA bill and joint resolution's LIS version records and actions list, read 2026-11-17 and bundled as one JSON object keyed by measure number: 1,555 measures, 2,612 version records, 4,746 actions. The source of every generated bill and legislator node."
type: dataset
retrieved: 2026-12-23
ttl_days: 7
location:
  - kind: url_template
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/{number}/
    description: One measure's version records — sponsors, cosponsors, titles, governor and effective dates.
  - kind: url_template
    value: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/{number}/actions/
    description: One measure's actions list — introduction, referral, reports, votes with roll calls.
artifacts:
  - sha256: 78729bb28b1d30bd3c0e4daf75b4f016d515cd8c7cb98d9d1a538717ec3362b1
    bytes: 14760343
    media_type: application/json
    retrieved: 2026-11-17
    from: 0
  - sha256: a78be60dfa43d504aa747611153823920ed010f1241ab6b7b5b9bc7a4b2d5c4f
    bytes: 15184359
    media_type: application/json
    retrieved: 2026-11-19
    from: 0
  - sha256: 73d8b358d06174be27c39a1bdb45e203f856c1e50be74c98b21e0bca08bd65bb
    bytes: 17036613
    media_type: application/json
    retrieved: 2026-12-17
    from: 0
  - sha256: 94b08c822d32764ada258faf0f89bdd3e43577f9e37d9405d81460f8105d9726
    bytes: 18068060
    media_type: application/json
    retrieved: 2026-12-23
    from: 0
---

Both LIS endpoints, read on 2026-11-17 for every HB, SB, HJR and SJR on the
[legislation list](lis-136-legislation-list.md) of the same day, and assembled by
[packages/ohio-legislature-lis](../../packages/ohio-legislature-lis/README.md)'s `fetch.py`.
The artifact is one JSON object keyed by measure number (`hb96`). Each value is
`{"record": [...], "actions": [...]}`, the two endpoints' responses unchanged. Keys are
sorted, so the same responses give the same bytes. The artifact is not something LIS
publishes: it was assembled here and added with `yidam vault put`. Each half can be
re-read from the URL templates above.

This is the source cited by every generated `bill` and `legislator` node, under
[extraction-authorship-2026-11](../decisions/extraction-authorship-2026-11.yml). That
decision left one question open: whether the bulk source should be a dataset entry or a
source pack. A dataset entry, refreshed in place, is the answer here. A refresh adds a new
artifact, and every generated edge's `source` keeps resolving to this entry.

## What it establishes

- **Coverage.** All 1,555 bills and joint resolutions have both halves. No measure's
  actions list was empty.
- **Per version record:** version label and date, short and long title, sponsors and
  cosponsors as LIS member records (`member_lpid`, name, chamber, district, party), subjects,
  and three dates: governor's signature, effective date and concurrence date. 99 measures
  carry a signature date.
- **An effective date can come with exceptions.** `effective_date` holds one date, and
  `effective_date_notes` states others in prose. HB 58 carries 2028-03-12 and the note
  "Certain provisions effective March 12, 2027".
- **Per action:** time occurred, chamber, an `action_code` whose family names the kind
  (`intro`, `refer`, `crpt`, `pass`, `concur`, `confer`, `govern`, ...), action text, result,
  and roll-call `yeas` and `nays` as member ids where a vote was taken.
- **The action vocabulary is small and closed in practice.** 47 distinct (family, text,
  result) combinations occur across 4,746 actions. The extractor's stage rule names every
  one of them.
- **Members.** 136 distinct LIS member ids sponsor or cosponsor at least one of these
  measures. LIS writes a disambiguator into some members' last names ("White, A.",
  "Thomas, J."). The `full_name` field does not carry one.

## What it does not establish

- **No signature action.** The actions list never records a governor's signature. That fact
  is only in the version records' `governor_signed_date`. A veto is an action
  (`Veto receipt`), and so is a line-item veto.
- **The `amended` flag on actions is unreliable.** It is false on HB 227's Senate
  substitute, which the House then concurred in. Whether the second chamber changed a
  measure has to be read from the action text.
- **No stage.** LIS states no lifecycle stage. Generated nodes' stages are the extractor's
  rule applied to these actions, and a version label is not one.
- **No hearings.** Committee meetings are a third endpoint and are not in this bundle.

## Currency

The 136th GA is sitting. Under [coverage-scope-2026-11](../decisions/coverage-scope-2026-11.yml)
this source takes the legislation list's 7-day TTL. A refresh re-runs the fetch, adds the new
artifact here, and re-runs the extractor in an `extract:` commit.
