# ohio-challenges — connector (stub)

**Source:** two kinds of record:
- Supreme Court of Ohio and appellate dockets and opinions (supremecourt.ohio.gov, which
  also publishes opinions by WebCite such as 2025-Ohio-914).
- Ohio Secretary of State referendum and initiative petition filings and certifications.

**Feeds:** `challenge` (type, filed date, forum, outcome) and its `contests` edges to `bill`
and `code-change`.

**Retrieval interface (planned):**
- `case(court, number) -> Challenge`. Returns the docket events, current posture and outcome.
- `petitions(ga) -> Vec<Challenge>`. Returns referendum and initiative filings against the
  assembly's acts.

The first target is Moe v. Yost (Supreme Court of Ohio 2025-0472). It is pending, and its
outcome is [open] in the corpus.
