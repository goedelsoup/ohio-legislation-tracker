"""Fetch every bill and joint resolution's LIS record and actions list into one bundle.

    python3 -I -m ohio_legislature_lis.fetch --ga 136 --list <legislation-list.json> --out <dir>

Reads the measure numbers from a cataloged legislation list (the artifact of
`lis-<ga>-legislation-list`), so the bundle covers exactly the universe coverage
is measured against. Requests run on --workers threads (default 1), each pausing between requests; a
measure already fetched into <dir>/raw is not fetched again, so an interrupted
run resumes. Writes <dir>/lis-<ga>-measure-records.json: a JSON object keyed by
measure number ("hb96"), each value {"record": [...], "actions": [...]},
sorted by key, so the same responses give the same bytes.
"""
import argparse, json, os, re, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://search-prod.lis.state.oh.us/api/v2/general_assembly_%s/legislation/%s/%s"
COVERED = ("hb", "sb", "hjr", "sjr")
UA = "ohio-legislation-tracker/0.1 (bulk coverage extraction; a few requests at a time)"


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            if i == tries - 1:
                raise
            time.sleep(2 ** (i + 1))


def numbers(list_path):
    out = []
    for m in json.load(open(list_path)):
        k = re.fullmatch(r"([a-z]+)(\d+)", m["number"])
        if k and k.group(1) in COVERED:
            out.append(m["number"])
    return sorted(set(out), key=lambda n: (COVERED.index(re.match(r"[a-z]+", n).group()), int(re.search(r"\d+", n).group())))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ga", default="136")
    ap.add_argument("--list", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pause", type=float, default=0.15)
    ap.add_argument("--workers", type=int, default=1)
    a = ap.parse_args(argv)
    raw = os.path.join(a.out, "raw")
    os.makedirs(raw, exist_ok=True)
    nums = numbers(a.list)
    def one(n):
        p = os.path.join(raw, n + ".json")
        if os.path.exists(p):
            return
        rec = get(BASE % (a.ga, n, ""))
        time.sleep(a.pause)
        act = get(BASE % (a.ga, n, "actions/"))
        time.sleep(a.pause)
        with open(p + ".tmp", "w") as f:
            json.dump({"record": rec, "actions": act}, f, sort_keys=True)
        os.replace(p + ".tmp", p)

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for i, _ in enumerate(ex.map(one, nums)):
            if i % 100 == 0:
                print("%d/%d" % (i, len(nums)), file=sys.stderr, flush=True)
    bundle = {n: json.load(open(os.path.join(raw, n + ".json"))) for n in nums}
    out = os.path.join(a.out, "lis-%s-measure-records.json" % a.ga)
    with open(out, "w") as f:
        json.dump(bundle, f, sort_keys=True, separators=(",", ":"))
    print(out)


if __name__ == "__main__":
    main()
