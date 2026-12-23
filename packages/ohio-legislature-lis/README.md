# ohio-legislature-lis — connector and bulk extractor

**Capability:** connector. It reads the Ohio Legislative Information System (LIS) API at
`search-prod.lis.state.oh.us/api/v2/`, the same data that legislature.ohio.gov renders. It
writes generated `bill` and `legislator` nodes under decision
[extraction-authorship-2026-11](../../.yidam/decisions/extraction-authorship-2026-11.yml).
It fills the coverage gap that [coverage-scope-2026-11](../../.yidam/decisions/coverage-scope-2026-11.yml)
defines. The `yidam due` coverage clock measures that gap against the bundle `fetch.py`
writes ([coverage-clock-2026-11](../../.yidam/decisions/coverage-clock-2026-11.yml)).

**Why Python, and why here.** The planned Rust connector,
[crates/ohio-legislature](../../crates/ohio-legislature/README.md), does not exist yet, and
no toolchain for it is provisioned. A `crates/Cargo.toml` would switch on the cargo steps of
`mise run ci`. Connectors may be Python under `packages/`. This one uses only the standard
library of Python 3.9, so it needs nothing installed. When the Rust crate lands, the stage
rule and the crosswalk move with it: they are data and rules, not Python.

## Pieces

| File | What it does |
|---|---|
| `ohio_legislature_lis/fetch.py` | Fetches each listed bill and joint resolution's version records and actions into one bundle. It reads the measure numbers from the cataloged legislation list. Requests are paced, and an interrupted run resumes. |
| `ohio_legislature_lis/stage.py` | The fixed stage rule: classifies every action by code family and text, and walks the actions in order. An unrecognized action stops the bill. A bill both chambers passed is `sent-to-governor` from LIS's to-governor date. A bill still pending when its assembly adjourned is `died` ([stage-died-2026-12](../../.yidam/decisions/stage-died-2026-12.yml)). It also finds `next_date`, the earliest effective date still ahead, from `effective_date` and the dates its notes write out ([extracted-next-date-2026-12](../../.yidam/decisions/extracted-next-date-2026-12.yml)). |
| `ohio_legislature_lis/extract.py` | Writes nodes from a bundle. It prints a report, and writes only with `--write`. |
| `crosswalk.tsv` | LIS `member_lpid` → authored legislator node. Every line is checked by hand. |
| `fixtures/` | A small bundle sliced from a real one, for running offline. |

## Refreshing coverage

```sh
export PATH="$PWD/.yidam/bin:$PATH"
yidam catalog fetch lis-136-legislation-list         # the universe, 7-day TTL
python3 -I packages/ohio-legislature-lis/ohio_legislature_lis/fetch.py --ga 136 \
    --list "$(yidam vault path <list sha256>)" --out <scratch dir> --workers 3
yidam vault put <scratch dir>/lis-136-measure-records.json   # add the artifact to the catalog entry
python3 -I packages/ohio-legislature-lis/ohio_legislature_lis/extract.py \
    --bundle <bundle> --ga 136 --as-of <retrieved date> --source lis-136-measure-records         # dry run: read the report
python3 -I packages/ohio-legislature-lis/ohio_legislature_lis/extract.py ... --write
git add .yidam/corpus/bill .yidam/corpus/legislator && git commit -m "extract: ..."
yidam due                                            # the coverage clock reads the new bundle
```

The clock reads the newest artifact of `lis-136-measure-records`. Until `vault put` records
a new bundle, it measures the old one. After the entry's 7-day TTL, it reports
`unmeasurable` rather than an old gap.

Commit the extractor's output and nothing else, in an `extract:` commit. That verb is what
marks the nodes as generated. A hand edit in the same commit would turn them into authored
nodes the next run cannot refresh.

## Closing an assembly

Once both journals show a sine die adjournment, add `adjourned: <date>` to the assembly's
`general-assembly` node and commit it. The next extraction from a bundle read after that date
writes every pending measure as `died`, with `stage_reached` saying where it stopped. The
report lists the authored bills to revise by hand.

## What the report asks of a person

- **Stopped bills.** These bills have an action the stage rule does not know. Extend
  `RULES` in `stage.py` when an action is genuinely new. A bill the rule cannot place stays a gap
  until the rule or the node is authored.
- **Authored disagreements.** An authored bill whose stage or short title differs from the
  source. Revise the node by hand (`revise:`). The extractor never will. A node carrying an
  act's popular name agrees with an LIS title of "Enact [the] <name>", since the bill class
  allows either; any other difference is reported. A `next_date` LIS gives and the node
  lacks is reported too.
- **A STOP on a legislator.** An lpid with no crosswalk line wants a file that is authored,
  or two lpids want one file. Decide who is who, and add the line.

## Offline mode

`fixtures/lis-136-sample.json` holds a few real measures from the 2026-11-17 bundle. It
covers an introduction-only bill, a bill passed and enacted, a bill awaiting concurrence
(HB 3), and a joint resolution. Run the extractor against it to check a change to the rule
without the network:

```sh
python3 -I packages/ohio-legislature-lis/ohio_legislature_lis/extract.py \
    --bundle packages/ohio-legislature-lis/fixtures/lis-136-sample.json \
    --as-of 2026-11-17 --source lis-136-measure-records
```
