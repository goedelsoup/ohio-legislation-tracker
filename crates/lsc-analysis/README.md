# lsc-analysis — connector (stub)

**Source:** Ohio Legislative Service Commission bill analyses, fiscal notes and local impact
statements, and comparative documents, published per version on legislature.ohio.gov.

**Feeds:** `code-change`, which takes the section list and the nature of each change from the
analysis. It also feeds `impact`, which takes fiscal effects from the fiscal note. Each
document becomes a catalog entry, so impacts can move from [inference] to [verified].

**Retrieval interface (planned):**
- `analysis(ga, number, version_label) -> Analysis`. Returns the sections enacted, amended and
  repealed, with a summary per change.
- `fiscal_note(ga, number, version_label) -> FiscalNote`. Returns the state and local fiscal
  effects by fund and fiscal year.
