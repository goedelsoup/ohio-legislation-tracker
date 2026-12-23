"""The fixed stage rule: a bill's lifecycle `stage` from its LIS actions list.

Decision extraction-authorship-2026-11 requires that stage is computed by a fixed
rule, and that an action the rule does not recognize stops the bill rather than
being guessed. So every action is classified by its `action_code` family and its
`action` text against the tables below, and anything outside them is an error.
A version label ("As Enrolled") is never read.

The actions are walked in the order they occurred. The originating chamber is the
measure's prefix (HB/HJR: house; SB/SJR: senate). The state after the last action
is the stage, with three facts from the version records applied on top: a
to-governor date makes a bill both chambers have passed `sent-to-governor`, a
governor's signature date makes it `enacted`, and an effective date on or before
the as-of date makes it `effective`. LIS lists no presentment as an action, so the
to-governor date is the only place it says so.

Whether the first chamber owes a concurrence is read from the action texts, not from
the actions' `amended` flag, which LIS leaves false on substitutes the first chamber
then concurred in (HB 227). The second chamber changed the measure if it reported
it "Substitute" or "Amended", or passed it "Passed - Amended". After a changed
second-chamber passage the state is `awaiting-concurrence` (decision
stage-awaiting-concurrence-2026-11) until the first chamber concurs or refuses. A
conference is `in-conference` until both chambers agree to the report.

A floor vote that fails makes the bill `failed` (SB 281, House, 46-48, December 2026).
A later action, such as a passage on reconsideration, moves it on as any other would.

A measure still in one of the `PENDING` stages when its General Assembly adjourned sine die
is `died` (decision stage-died-2026-12). `at_adjournment` applies that after `compute`,
because the adjournment is a fact about the assembly and not one of the bill's actions.

A veto receipt makes the bill `vetoed`, and no signature date then overrides it.
A line-item veto receipt or an item override changes nothing: the bill was
signed, and the signature date says so.

A whole-bill veto is overridden only when both chambers have passed the bill
notwithstanding the Governor's objections; the stage is then `veto-overridden`.
One chamber's override leaves it `vetoed`: the other chamber may still fail or
never vote (SB 278, December 2026). An objection sustained changes nothing — for
a whole-bill veto the bill stays `vetoed`, and for an item veto the bill was
signed.
"""
import datetime
import re
from collections import namedtuple

Result = namedtuple("Result", "stage introduced error")

# (action_code family, action text) → transition. A text of None matches any text
# for that family. A transition is a function name below, or "ignore".
RULES = [
    ("intro", re.compile(r"^(Introduced|Offered)$"), "introduce"),
    ("intro", "Adopted", "passage"),                       # a joint resolution adopted on the day offered
    ("refer", re.compile(r"^(Refer to Committee|Re-referred|Recommitted)$"), "refer"),
    ("crpt", re.compile(r"^(Re-referred|Recommitted)$"), "refer"),
    ("motion", "Re-referred", "refer"),
    ("crpt", re.compile(r"^Reported( - (Substitute|Amended))*$"), "report"),
    ("crpt", re.compile(r"^Reported( - (Substitute|Amended))* - Re-referred to .+$"), "refer"),
    ("pass", re.compile(r"^(Passed|Passed - Amended|Adopted)$"), "passage"),
    ("final", "Failed passage", "fail"),
    ("imm_consid", "Resolution for Immediate Adoption - Agreed To", "passage"),
    ("imm_consid", "Resolution for Immediate Adoption - Agreed to without objection", "ignore"),
    ("motion", "Informally passed", "ignore"),
    ("infpass", "Informally passed", "ignore"),
    ("motion", "Motion to reconsider", "ignore"),         # the vote that follows is its own action
    ("concur", re.compile(r"^Concurred in (House|Senate) amendments$"), "concur"),
    ("msg", re.compile(r"^Concurred in (House|Senate) amendments$"), "concur"),
    ("concur", re.compile(r"^Refused to concur in (House|Senate) amendments$"), "conference"),
    ("msg", re.compile(r"^Refused to concur in (House|Senate) amendments$"), "conference"),
    ("concur", "Insist on amendments; asks for committee of conference", "conference"),
    ("confer", re.compile(r"^Conference managers: .+$"), "conference"),
    ("confer", "Conference report agreed to", "conference-agreed"),
    ("govern", "Veto receipt", "veto"),
    ("govern", re.compile(r"^[Ll]ine item veto receipt$"), "ignore"),
    ("govern", "Item passed notwithstanding objections of the Governor", "ignore"),
    ("govern", "Passed notwithstanding objections of the Governor", "override"),
    ("govern", "Objection of the Governor sustained", "ignore"),
]

ORDER = ["introduced", "in-committee", "reported", "passed-originating-chamber",
         "in-second-chamber", "awaiting-concurrence", "in-conference", "passed-both-chambers",
         "sent-to-governor", "enacted", "vetoed", "veto-overridden", "effective"]


# The stages a sine die adjournment ends. Past these, both chambers have passed the measure.
PENDING = ORDER[:ORDER.index("passed-both-chambers")]


def at_adjournment(stage, adjourned, as_of):
    """(stage, stage_reached) once the assembly's adjournment is taken into account.

    The bundle must have been read after the adjournment date: one read on the day may
    predate that day's actions. With no date, nothing dies.
    """
    if adjourned and as_of > adjourned and stage in PENDING:
        return "died", stage
    return stage, None


def family(code):
    return (code or "").rsplit("_", 1)[0]


def classify(a):
    fam, text = family(a.get("action_code")), (a.get("action") or "").strip()
    for f, t, tr in RULES:
        if f != fam:
            continue
        if t is None or (isinstance(t, str) and t == text) or (not isinstance(t, str) and t.match(text)):
            return tr
    return None


def compute(actions, record, origin, as_of):
    acts = sorted(actions, key=lambda a: a.get("occurred") or "")
    stage, introduced, changed, agreed, vetoed = None, None, False, set(), False
    overridden = set()
    for a in acts:
        tr = classify(a)
        day = (a.get("occurred") or "")[:10]
        if tr is None:
            return Result(None, None, "unrecognized action %r (%s) on %s" % (a.get("action"), a.get("action_code"), day))
        if tr == "ignore":
            continue
        here = (a.get("chamber") or "").lower()
        first = here == origin
        text = a.get("action") or ""
        if tr == "introduce":
            if first:
                stage = "introduced"
                introduced = introduced or day
            else:
                stage = "in-second-chamber"
        elif tr == "refer":
            stage = "in-committee" if first else "in-second-chamber"
        elif tr == "report":
            if first:
                stage = "reported"
            else:
                stage = "in-second-chamber"
                changed = changed or "Substitute" in text or "Amended" in text
        elif tr == "passage":
            if (a.get("result") or "Passed") not in ("Passed", "Adopted"):
                return Result(None, None, "passage action with result %r on %s" % (a.get("result"), day))
            if first:
                introduced = introduced or day
                stage = "passed-originating-chamber"
            else:
                changed = changed or "Amended" in text
                stage = "awaiting-concurrence" if changed else "passed-both-chambers"
        elif tr == "fail":
            if a.get("result") != "Failed":
                return Result(None, None, "failed-passage action with result %r on %s" % (a.get("result"), day))
            stage = "failed"
        elif tr == "concur":
            if not first:
                return Result(None, None, "concurrence recorded in the second chamber on %s" % day)
            stage = "passed-both-chambers"
        elif tr == "conference":
            stage = "in-conference"
        elif tr == "conference-agreed":
            agreed.add(here)
            stage = "passed-both-chambers" if len(agreed) == 2 else "in-conference"
        elif tr == "veto":
            stage, vetoed = "vetoed", True
        elif tr == "override":
            if not vetoed:
                return Result(None, None, "override with no veto receipt on %s" % day)
            if (a.get("result") or "Passed") != "Passed":
                return Result(None, None, "override action with result %r on %s" % (a.get("result"), day))
            overridden.add(here)
            stage = "veto-overridden" if len(overridden) == 2 else "vetoed"
    if stage is None:
        return Result(None, None, "no actions")
    if introduced is None:
        return Result(None, None, "no introduction in the originating chamber")
    if not vetoed:
        if stage == "passed-both-chambers" and any(
                (r.get("to_governor_date") or "9999")[:10] <= as_of for r in record):
            stage = "sent-to-governor"
        if any(r.get("governor_signed_date") for r in record):
            stage = "enacted"
        effective = [r["effective_date"][:10] for r in record if r.get("effective_date")]
        if effective and min(effective) <= as_of:
            stage = "effective"
    return Result(stage, introduced, None)


MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august",
          "september", "october", "november", "december"]
NOTE_DATE = re.compile(r"\b(%s) (\d{1,2}), (\d{4})\b|\b(\d{1,2})/(\d{1,2})/(\d{4}|\d{2})\b" % "|".join(MONTHS), re.I)


def note_dates(text):
    """Every full date an `effective_date_notes` states, as YYYY-MM-DD."""
    out = []
    for month, d, y, m2, d2, y2 in NOTE_DATE.findall(text or ""):
        m = MONTHS.index(month.lower()) + 1 if month else int(m2)
        year = int(y or y2)
        out.append(datetime.date(year + 2000 if year < 100 else year, m, int(d or d2)).isoformat())
    return out


def next_date(record, stage, as_of):
    """The earliest date after `as_of` on which LIS says any of an enacted measure takes effect.

    `effective_date` alone is not enough: it can be the last of several. HB 58 carries
    2028-03-12 with the note "Certain provisions effective March 12, 2027", so the notes'
    dates count too. A measure already `effective` may still have provisions to come.
    None when the measure is not law or LIS names no later date.
    """
    if stage not in ("enacted", "effective", "veto-overridden"):
        return None
    dates = []
    for r in record:
        if r.get("effective_date"):
            dates.append(r["effective_date"][:10])
        dates += note_dates(r.get("effective_date_notes"))
    return min((d for d in dates if d > as_of), default=None)


def compatible(authored, computed):
    """An authored stage the source cannot contradict: `effective` is later than `enacted`
    when the record carries no effective date, `in-committee` covers `introduced`, and
    `sent-to-governor` follows `passed-both-chambers`: LIS may post the to-governor date late."""
    return (authored, computed) in {("effective", "enacted"), ("in-committee", "introduced"),
                                    ("sent-to-governor", "passed-both-chambers")}
