# jlec-lobbying — connector (stub)

**Source:** the Ohio Joint Legislative Ethics Committee's lobbyist registrations and
employer activity reports. Reports name the bills lobbied on, by employer, per reporting
period.

**Feeds:** `organization`, as the lobbying employer, through the `lobbied-on` edge to `bill`.
This edge is declared and has no instances until this connector runs.

**Retrieval interface (planned):**
- `employers(ga) -> Vec<Organization>`
- `activity(employer, period) -> Vec<(BillRef, Period)>`
