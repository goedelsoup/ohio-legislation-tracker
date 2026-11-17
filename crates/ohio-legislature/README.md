# ohio-legislature — connector (stub)

**Source:** legislature.ohio.gov, the Ohio General Assembly's own site. It has per-bill
status pages, version texts (As Introduced through As Enrolled), action history, sponsor
and cosponsor lists, committee pages and posted testimony. This is the source of record for
lifecycle stage. Aggregators are not substitutes.

**Feeds:** `bill`, `bill-version`, `legislative-action`, `legislator`, `committee`, and
`organization` through testimony (`testified-on`).

**Retrieval interface (planned):**
- `bill(ga: u16, number: &str) -> Bill`. Returns status, stage, sponsors, and the version and
  action lists.
- `versions(ga, number) -> Vec<BillVersion>`. Returns the label, date, LSC draft number and
  text URL for each version.
- `actions(ga, number) -> Vec<LegislativeAction>`. Returns the type, date, tally, journal
  reference and committee for each action.
- `testimony(ga, number) -> Vec<(Organization, Position)>`.

The connector is cached with a 1-day TTL during session and an offline mode backed by
committed fixtures. It is the first crate to build: it unblocks the `bill-intake` skill and
fills the version dates and LSC draft numbers the seed left [open].

**Interim:** until this crate is built, bulk coverage runs through the Python connector in
[packages/ohio-legislature-lis](../../packages/ohio-legislature-lis/README.md). It reads the
LIS API, the data behind legislature.ohio.gov, and writes generated `bill` and `legislator`
nodes. The stage rule and the member crosswalk there should move into this crate when it
exists.
