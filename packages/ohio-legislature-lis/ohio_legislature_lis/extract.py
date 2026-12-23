"""Write generated `bill` and `legislator` nodes from an LIS measure-records bundle.

    python3 -I packages/ohio-legislature-lis/ohio_legislature_lis/extract.py \
        --bundle <lis-136-measure-records.json> --ga 136 --as-of 2026-11-17 \
        --source lis-136-measure-records [--write]

Without --write it changes nothing and prints the report. The rules are decision
extraction-authorship-2026-11's:

- A node is generated while the last commit that touched it is an `extract:`
  commit, and authored otherwise. A node with uncommitted changes counts as
  authored. The extractor creates missing nodes, rewrites generated ones, and
  never writes an authored one; where an authored bill's stage or short title
  or `lis_path` disagrees with the source, it reports the disagreement. So too
  where the source gives a `next_date` the node does not carry.
- Stage comes from `stage.py`'s fixed rule over the actions list. An action the
  rule does not know stops that bill, and the bill is reported, not written.
- Once the assembly's own node carries an `adjourned` date earlier than --as-of, a
  measure still pending is `died`, and `stage_reached` says where it stopped
  (decision stage-died-2026-12).
- `next_date` is the earliest effective date still ahead, from the version
  records' `effective_date` and its notes. A bill with none carries none.
- Sponsors are matched by LIS `member_lpid` through `crosswalk.tsv`, never by
  name. A sponsor with no entry gets a generated legislator node, filed under
  its full name without middle initials; if that file is authored, or two identifiers want the same
  file, the extraction stops (exit 2) until the crosswalk says who is who.
"""
import argparse, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stage as stage_rule  # noqa: E402

PKG = os.path.dirname(HERE)
PREFIX = {"hb": ("House Bill", "HB", "bill", "house"),
          "sb": ("Senate Bill", "SB", "bill", "senate"),
          "hjr": ("House Joint Resolution", "HJR", "joint-resolution", "house"),
          "sjr": ("Senate Joint Resolution", "SJR", "joint-resolution", "senate")}
PARTY = {"party_republican_1": "republican", "party_democrat_1": "democratic",
         "party_democratic_1": "democratic", "party_independent_1": "independent"}


def ordinal(n):
    n = int(n)
    return "%d%s" % (n, "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower().replace("'", ""))
    return s.strip("-")


def yq(s):
    """A YAML scalar that round-trips: quote anything with a character YAML reads specially."""
    s = re.sub(r"\s+", " ", s or "").strip()
    if s == "" or re.search(r"[:#\[\]{}&*!|>'\"%@`,?]|^[-\s]|\s$", s) or s.lower() in ("yes", "no", "true", "false", "null", "on", "off"):
        return '"%s"' % s.replace("\\", "\\\\").replace('"', '\\"')
    return s


def last_verbs(root, dirs):
    """Map each file under `dirs` to the subject of the last commit that touched it."""
    out = subprocess.run(["git", "-C", root, "log", "--format=%x00%s", "--name-only", "--"] + dirs,
                         capture_output=True, text=True, check=True).stdout
    last = {}
    for block in out.split("\x00")[1:]:
        lines = block.split("\n")
        subj = lines[0]
        for f in lines[1:]:
            if f and f not in last:
                last[f] = subj
    dirty = subprocess.run(["git", "-C", root, "status", "--porcelain", "--"] + dirs,
                           capture_output=True, text=True, check=True).stdout
    for line in dirty.splitlines():
        last[line[3:].strip()] = "(uncommitted)"
    return last


def title_compatible(node, source):
    """Whether an authored node's short_title agrees with LIS's.

    The bill class allows a short title or a popular name. LIS often gives an act's popular
    name as "Enact [the] <name>", so a node carrying <name> agrees with it. Any other
    difference, even of punctuation, is still reported.
    """
    source = re.sub(r"\s+", " ", source).strip()
    if node == source:
        return True
    m = re.match(r"Enact (?:the )?(.+)$", source)
    return bool(m and node == m.group(1))


def latest_version(record):
    return max(record, key=lambda r: (r.get("formatted_version") or "", r.get("revno") or 0))


def adjourned_date(root, corpus, ga):
    """The assembly's sine die date from its own node, or None while it sits."""
    path = os.path.join(root, corpus, "general-assembly", "%s-general-assembly.yml" % ordinal(ga))
    m = re.search(r"^  adjourned: *[\"']?(\d{4}-\d{2}-\d{2})", open(path, encoding="utf-8").read(), re.M)
    return m.group(1) if m else None


def members(v, key):
    m = v.get(key) or []
    return m if isinstance(m, list) else []


def load_crosswalk(path):
    cw = {}
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if line:
            lpid, node = line.split()
            cw[lpid] = node
    return cw


def bill_yaml(ga, num, info, sponsor_files, source):
    long, short, mtype, chamber = PREFIX[info["prefix"]]
    n = info["n"]
    ga_file = "%s-general-assembly.yml" % ordinal(ga)
    primaries = len(info["primary"])
    desc = ('%s %s of the %s General Assembly, "%s". Generated from the LIS record and actions '
            "list in [%s](../../catalog/%s.md) by the ohio-legislature-lis extractor: %d primary "
            "sponsor%s and %d cosponsor%s, and a stage computed by its fixed rule from the actions "
            "as of %s%s. Nothing here is analysis; the first hand edit makes this node authored."
            % (long, n, ordinal(ga), info["short_title"], source, source, primaries,
               "" if primaries == 1 else "s", len(info["co"]), "" if len(info["co"]) == 1 else "s",
               info["as_of"],
               " and the assembly's adjournment on %s" % info["adjourned"] if info["stage"] == "died" else ""))
    out = ["class: bill",
           "label: %s" % yq("%s %s (%s GA) — %s" % (short, n, ordinal(ga), info["short_title"])),
           "description: |"]
    out += ["  " + l for l in wrap(desc)]
    out += ["properties:",
            "  number: %s %s" % (short, n),
            "  lis_path: %s" % info["lis_path"],
            "  measure_type: %s" % mtype,
            "  originating_chamber: %s" % chamber,
            "  short_title: %s" % yq(info["short_title"]),
            "  introduced: %s" % info["introduced"],
            "  stage: %s" % info["stage"]]
    if info["stage_reached"]:
        out += ["  stage_reached: %s" % info["stage_reached"]]
    out += ["  stage_as_of: %s" % info["as_of"]]
    if info["next_date"]:
        out += ["  next_date: %s" % info["next_date"]]
    out += ["links:",
            "  - target: ../general-assembly/%s" % ga_file,
            "    relationship: introduced-in"]
    seen = set()
    for f in sponsor_files:
        if f in seen:
            continue
        seen.add(f)
        out += ["  - target: ../legislator/%s" % f,
                "    relationship: sponsored-by",
                "    claim_tag: verified",
                "    source: %s" % source]
    out += ["  - target: ../bill.ont.yml", "    relationship: instance-of"]
    return "\n".join(out) + "\n"


def legislator_yaml(ga, m, source):
    title = "Rep." if m["chamber"] == "house" else "Sen."
    party = m["party"]
    desc = ("%s %s, %s member of the Ohio %s from the %s District in the %s General Assembly, "
            "as LIS lists the member (`%s`) in [%s](../../catalog/%s.md). Generated by the "
            "ohio-legislature-lis extractor because a bill it wrote names this member as a "
            "sponsor; the first hand edit makes this node authored."
            % (title, m["name"], party.capitalize() if party in PARTY.values() else "a",
               "House" if m["chamber"] == "house" else "Senate", ordinal(m["district"]),
               ordinal(ga), m["lpid"], source, source))
    out = ["class: legislator",
           "label: %s" % yq("%s %s" % (title, m["name"])),
           "description: |"]
    out += ["  " + l for l in wrap(desc)]
    out += ["properties:",
            "  chamber: %s" % m["chamber"],
            "  district: %d" % int(m["district"]),
            "  party: %s" % party,
            "links:",
            "  - target: ../general-assembly/%s-general-assembly.yml" % ordinal(ga),
            "    relationship: serves-in",
            "    claim_tag: verified",
            "    source: %s" % source,
            "  - target: ../legislator.ont.yml",
            "    relationship: instance-of"]
    return "\n".join(out) + "\n"


def wrap(text, width=92):
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w) if cur else w
    if cur:
        lines.append(cur)
    return lines


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--ga", default="136")
    ap.add_argument("--as-of", required=True, help="the date the bundle was retrieved")
    ap.add_argument("--source", required=True, help="catalog entry id the bundle is an artifact of")
    ap.add_argument("--root", default=".")
    ap.add_argument("--crosswalk", default=os.path.join(PKG, "crosswalk.tsv"))
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)

    corpus = ".yidam/corpus"
    bills_dir, leg_dir = corpus + "/bill", corpus + "/legislator"
    last = last_verbs(a.root, [bills_dir, leg_dir])

    def generated(rel):
        return last.get(rel, "").startswith("extract:")

    adjourned = adjourned_date(a.root, corpus, a.ga)
    cw = load_crosswalk(a.crosswalk)
    for lpid, node in cw.items():
        if not os.path.exists(os.path.join(a.root, leg_dir, node)):
            sys.exit("crosswalk names %s for %s, which does not exist" % (node, lpid))

    bundle = json.load(open(a.bundle))
    stopped, disagree, bills, new_members = [], [], {}, {}

    for num, d in bundle.items():
        k = re.fullmatch(r"([a-z]+)(\d+)", num)
        prefix, n = k.group(1), int(k.group(2))
        if not d["record"]:
            stopped.append((num, "no version record"))
            continue
        v = latest_version(d["record"])
        res = stage_rule.compute(d["actions"], d["record"], PREFIX[prefix][3], a.as_of)
        if res.error:
            stopped.append((num, res.error))
            continue
        stage, reached = stage_rule.at_adjournment(res.stage, adjourned, a.as_of)
        files = []
        for m in members(v, "sponsors") + members(v, "cosponsors"):
            lpid = m["member_lpid"]
            if lpid in cw:
                files.append(cw[lpid])
                continue
            # full_name, not first + last: LIS writes a disambiguator into last_name
            # ("White, A."). Middle initials are dropped from the name and so the file.
            name = " ".join(w for w in m["full_name"].split() if not re.fullmatch(r"[A-Z]\.", w))
            info = {"lpid": lpid, "name": name,
                    "chamber": m["chamber"].lower(), "district": m["district"],
                    "party": PARTY.get(m["party"], "other")}
            f = slug(info["name"]) + ".yml"
            prev = new_members.get(f)
            if prev and prev["lpid"] != lpid:
                sys.exit("STOP: %s and %s both want legislator/%s; add one or both to the crosswalk" % (prev["lpid"], lpid, f))
            new_members[f] = info
            files.append(f)
        # LIS blanks the short title on some later versions (SJR 5); take the latest one given.
        titled = [r for r in d["record"] if (r.get("short_title") or "").strip()]
        if not titled:
            stopped.append((num, "no version record gives a short title"))
            continue
        bills[num] = {"prefix": prefix, "n": n, "short_title": latest_version(titled)["short_title"],
                      "lis_path": v["versions"],
                      "introduced": res.introduced, "stage": stage, "stage_reached": reached,
                      "adjourned": adjourned, "as_of": a.as_of,
                      "next_date": stage_rule.next_date(d["record"], stage, a.as_of),
                      "primary": members(v, "sponsors"), "co": members(v, "cosponsors"), "files": files}

    # A generated member's file must not be an authored node the crosswalk does not name.
    for f, m in sorted(new_members.items()):
        rel = leg_dir + "/" + f
        if os.path.exists(os.path.join(a.root, rel)) and not generated(rel):
            sys.exit("STOP: %s (%s) has no crosswalk entry, and legislator/%s is authored. "
                     "If they are the same member, add `%s %s` to the crosswalk." % (m["lpid"], m["name"], f, m["lpid"], f))

    counts = {"bill-created": 0, "bill-rewritten": 0, "bill-unchanged": 0, "bill-authored": 0,
              "legislator-created": 0, "legislator-rewritten": 0, "legislator-unchanged": 0}

    def put(rel, text, kind):
        path = os.path.join(a.root, rel)
        if os.path.exists(path):
            if open(path, encoding="utf-8").read() == text:
                counts[kind + "-unchanged"] += 1
                return
            counts[kind + "-rewritten"] += 1
        else:
            counts[kind + "-created"] += 1
        if a.write:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)

    for f, m in sorted(new_members.items()):
        put(leg_dir + "/" + f, legislator_yaml(a.ga, m, a.source), "legislator")

    for num, info in sorted(bills.items(), key=lambda kv: (list(PREFIX).index(kv[1]["prefix"]), kv[1]["n"])):
        f = "%s-%d-%s.yml" % (info["prefix"], info["n"], ordinal(a.ga))
        rel = bills_dir + "/" + f
        if os.path.exists(os.path.join(a.root, rel)) and not generated(rel):
            counts["bill-authored"] += 1
            t = open(os.path.join(a.root, rel), encoding="utf-8").read()
            have = re.search(r"^  stage: *(\S+)", t, re.M)
            have = have.group(1) if have else None
            if have != info["stage"] and not stage_rule.compatible(have, info["stage"]):
                disagree.append((f, "stage", have, info["stage"]))
            got = re.search(r"^  stage_reached: *(\S+)", t, re.M)
            got = got.group(1) if got else None
            if got != info["stage_reached"] and not stage_rule.compatible(got, info["stage_reached"]):
                disagree.append((f, "stage_reached", got, info["stage_reached"]))
            title = re.search(r"^  short_title: *(.+)$", t, re.M)
            title = title.group(1).strip().strip('"') if title else None
            if not title_compatible(title, info["short_title"]):
                disagree.append((f, "short_title", title, info["short_title"]))
            path = re.search(r"^  lis_path: *(\S+)", t, re.M)
            path = path.group(1) if path else None
            if path != info["lis_path"]:
                disagree.append((f, "lis_path", path, info["lis_path"]))
            nxt = re.search(r"^  next_date: *(\S+)", t, re.M)
            nxt = nxt.group(1) if nxt else None
            if info["next_date"] and nxt != info["next_date"]:
                disagree.append((f, "next_date", nxt, info["next_date"]))
            continue
        put(rel, bill_yaml(a.ga, num, info, info["files"], a.source), "bill")

    print("%s against %s, as of %s%s" % (os.path.basename(a.bundle), a.source, a.as_of, "" if a.write else " (dry run)"))
    for k, v in counts.items():
        print("  %-22s %d" % (k, v))
    print("  %-22s %d" % ("bill-stopped", len(stopped)))
    if stopped:
        print("stopped (not written; the stage rule does not cover them):")
        for num, why in stopped:
            print("  %s: %s" % (num, why))
    if disagree:
        print("authored nodes that disagree with the source (revise by hand):")
        for f, field, have, src in disagree:
            print("  %s %s: node %r, source %r" % (f, field, have, src))


if __name__ == "__main__":
    main()
