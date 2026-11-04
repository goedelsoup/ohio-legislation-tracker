# ohio-admin-code — connector (stub)

**Source:** codes.ohio.gov, for Ohio Administrative Code rule text, authority and
amplification. The Register of Ohio provides rule filings (proposed, emergency, final,
rescinded) and JCARR status.

**Feeds:** `administrative-rule` (rule number, agency, status, `implements` from the "Rule
Amplifies" line), and `organization` for the promulgating agency.

**Retrieval interface (planned):**
- `rule(number: &str) -> AdministrativeRule`. Returns the heading, effective date, authority,
  amplified sections and review date.
- `filings(number) -> Vec<RuleFiling>`. Returns the Register history, including emergency
  versions.
