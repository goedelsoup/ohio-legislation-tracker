"""The fixed stage rule: a bill's lifecycle `stage` from its LIS actions list.

Decision extraction-authorship-2026-11 requires that stage is computed by a fixed
rule, and that an action the rule does not recognize stops the bill rather than
being guessed. So every action is classified by its `action_code` family and its
`action` text against the tables below, and anything outside them is an error.
A version label ("As Enrolled") is never read.

The actions are walked in the order they occurred. The originating chamber is the
measure's prefix (HB/HJR: house; SB/SJR: senate). The state after the last action
is the stage, with two facts from the version records applied on top: a
governor's signature date makes it `enacted`, and an effective date on or before
the as-of date makes it `effective`.

Whether the first chamber owes a concurrence is read from the action texts, not from
the actions' `amended` flag, which LIS leaves false on substitutes the first chamber
then concurred in (HB 227). The second chamber changed the measure if it reported
it "Substitute" or "Amended", or passed it "Passed - Amended". After a changed
second-chamber passage the state is `concurrence-pending`. The class has no value
for that, so a bill left there is reported, not written. A conference is
`in-conference` until both chambers agree to the report.

A veto receipt makes the bill `vetoed`, and no signature date then overrides it.
A line-item veto receipt or an item override changes nothing: the bill was
signed, and the signature date says so.
"""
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
]

ORDER = ["introduced", "in-committee", "reported", "passed-originating-chamber",
         "in-second-chamber", "concurrence-pending", "in-conference", "passed-both-chambers",
         "sent-to-governor", "enacted", "vetoed", "veto-overridden", "effective"]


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
                stage = "concurrence-pending" if changed else "passed-both-chambers"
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
    if stage is None:
        return Result(None, None, "no actions")
    if introduced is None:
        return Result(None, None, "no introduction in the originating chamber")
    if not vetoed:
        if any(r.get("governor_signed_date") for r in record):
            stage = "enacted"
        effective = [r["effective_date"][:10] for r in record if r.get("effective_date")]
        if effective and min(effective) <= as_of:
            stage = "effective"
    if stage == "concurrence-pending":
        return Result(None, None, "passed the second chamber changed; concurrence pending, and the class has no stage for that")
    return Result(stage, introduced, None)


def compatible(authored, computed):
    """An authored stage the source cannot contradict: `effective` is later than `enacted`
    when the record carries no effective date, and `in-committee` covers `introduced`."""
    return (authored, computed) in {("effective", "enacted"), ("in-committee", "introduced")}
