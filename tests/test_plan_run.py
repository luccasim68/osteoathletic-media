#!/usr/bin/env python3
"""Kill-switch and recovery tests for tools/plan_run.py. No platform is touched.

Each scenario copies the real repo state into a temp folder, changes halt.json /
posted.json there, and checks what plan_run would allow. Run:
  python3 tests/test_plan_run.py
"""
import json, os, shutil, subprocess, sys, tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import preflight  # noqa: E402
FILES = ["queue.json", "posted.json", "platforms.json", "halt.json", "meta/reels.json", "meta/review_ok.json"]


def clean_state(d):
    """Start every scenario without live halts, open publishes or a pending TikTok pilot (temp copy only)."""
    edit(d, "halt.json", lambda h: h.update({"halted": {}}))
    def f(data):
        for e in data["posted"]:
            for p, v in e["platforms"].items():
                if v.get("status") in ("publishing", "uncertain"):
                    v["status"] = "published"
                if p == "tiktok" and v.get("via") == "buffer":
                    v["verified_by_lucca"] = True
    edit(d, "posted.json", f)
    # Content review is Lucca's call, not what these tests check: in the temp copy, treat every
    # open REVIEW finding as cleared so a queue item waiting for review cannot fail the gate tests.
    # The real meta/review_ok.json is never touched; scenario 7 tests the REVIEW block itself.
    q = json.load(open(os.path.join(d, "queue.json")))["items"]
    platforms = json.load(open(os.path.join(d, "platforms.json")))
    meta = {r["id"]: r for r in json.load(open(os.path.join(d, "meta/reels.json"))).get("reels", [])}
    def g(ok):
        for it in q:
            codes = [x["code"] for x in preflight.check(it, meta.get(it["id"], {}), platforms, False) if x["level"] == "REVIEW"]
            if codes:
                e = ok.setdefault(it["id"], {})
                e["codes"] = sorted(set(e.get("codes", [])) | set(codes))
    edit(d, "meta/review_ok.json", g)


def run(mutate):
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "meta"))
    for f in FILES:
        shutil.copy(os.path.join(REPO, f), os.path.join(d, f))
    clean_state(d)
    mutate(d)
    out = os.path.join(d, "plan.json")
    subprocess.run([sys.executable, os.path.join(REPO, "tools/plan_run.py"), "--json", out],
                   env={**os.environ, "OAM_ROOT": d}, check=True, capture_output=True)
    res = json.load(open(out))
    shutil.rmtree(d)
    return res


def edit(d, f, fn):
    p = os.path.join(d, f)
    data = json.load(open(p))
    fn(data)
    json.dump(data, open(p, "w"), indent=1, ensure_ascii=False)


def entry(data, oid):
    for e in data["posted"]:
        if e["id"] == oid:
            return e
    e = {"id": oid, "platforms": {}}
    data["posted"].append(e)
    return e


fails = []


def expect(name, cond, res):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)
        print("   ", json.dumps(res))


# 0 baseline: all three may post, nothing posts OA-512 on youtube again (pilot already published)
r = run(lambda d: None)
expect("baseline: ig/yt/tt post", all(r[p]["action"] == "post" for p in r), r)
expect("baseline: youtube skips OA-512 (already published)", r["youtube"]["item"] != "OA-512", r)

# 1-3 kill switch per platform, others keep running
for p in ["instagram", "youtube", "tiktok"]:
    r = run(lambda d, p=p: edit(d, "halt.json", lambda h: h["halted"].update({p: {"reason": "test", "since": "2026-12-15"}})))
    others = [x for x in r if x != p]
    expect(f"halt {p}: {p} skipped", r[p]["action"] == "skip" and r[p]["reason"] == "halted", r)
    expect(f"halt {p}: others still post", all(r[x]["action"] == "post" for x in others), r)

# 4 recovery: IG + YT published, TikTok failed on OA-512 -> next run: IG/YT move on, TT does not re-pick OA-512
def partial(d):
    def f(data):
        e = entry(data, "OA-512")
        e["platforms"]["instagram"] = {"status": "published", "post_id": "x1", "posted_utc": "2026-12-16T00:31:00Z"}
        e["platforms"]["tiktok"] = {"status": "failed", "via": "buffer", "error": "test"}
    edit(d, "posted.json", f)
    edit(d, "halt.json", lambda h: h["halted"].update({"tiktok": {"reason": "failed publish OA-512 (test)"}}))
r = run(partial)
expect("partial: instagram never re-posts OA-512", r["instagram"].get("item") != "OA-512", r)
expect("partial: youtube never re-posts OA-512", r["youtube"].get("item") != "OA-512", r)
expect("partial: tiktok halted, no retry", r["tiktok"]["reason"] == "halted", r)

# 5 uncertain publish blocks only that platform
r = run(lambda d: edit(d, "posted.json", lambda data: entry(data, "OA-501")["platforms"].update(
    {"instagram": {"status": "uncertain"}})))
expect("uncertain instagram: instagram blocked (recovery)", r["instagram"]["reason"] == "recovery", r)
expect("uncertain instagram: youtube/tiktok still post", r["youtube"]["action"] == "post" and r["tiktok"]["action"] == "post", r)

# 6 TikTok pilot: the first automated buffer post blocks further TikTok posts until Lucca verifies it
def only_pilot(data, verified):
    for e in data["posted"]:
        t = e["platforms"].get("tiktok")
        if t and t.get("via") == "buffer":
            e["platforms"].pop("tiktok")
    entry(data, "OA-512")["platforms"]["tiktok"] = dict({"status": "published", "via": "buffer", "post_id": "b1"}, **verified)
r = run(lambda d: edit(d, "posted.json", lambda data: only_pilot(data, {})))
expect("pilot: second tiktok waits for Lucca", r["tiktok"]["reason"] == "pilot_wait", r)
# 6b after a verified pilot, a later unverified buffer post does not block
def later(data):
    only_pilot(data, {"verified_by_lucca": True})
    nxt = next(e for e in data["posted"] if e["id"] != "OA-512")
    nxt["platforms"]["tiktok"] = {"status": "published", "via": "buffer", "post_id": "b2"}
r = run(lambda d: edit(d, "posted.json", later))
expect("pilot verified: later unverified tiktok post does not block", r["tiktok"]["action"] == "post", r)
r = run(lambda d: edit(d, "posted.json", lambda data: entry(data, "OA-512")["platforms"].update(
    {"tiktok": {"status": "published", "via": "buffer", "post_id": "b1", "verified_by_lucca": True}})))
expect("pilot verified: tiktok posts next item", r["tiktok"]["action"] == "post" and r["tiktok"]["item"] != "OA-512", r)

# 7 REVIEW finding keeps the item off every platform until cleared; the next clean item is posted instead
# Target the item plan_run would post next on Instagram (state-independent, not items[0]).
ig_next = run(lambda d: None)["instagram"].get("item")
def review(d):
    def f(q):
        it = next(i for i in q["items"] if i["id"] == ig_next)
        it["caption"] = it["caption"] + "\nThis causes pain."
    edit(d, "queue.json", f)
    edit(d, "meta/review_ok.json", lambda ok: ok.pop(ig_next, None))
r = run(review)
expect("review: unreviewed REVIEW item is never posted",
       all(r[p].get("action") != "post" or r[p]["item"] != ig_next for p in r), r)
expect("review: next clean item is posted, blocked one is listed",
       r["instagram"]["action"] == "post" and ig_next in [x["item"] for x in r["instagram"]["passed_over"]], r)
# 7b nothing clean left -> skip, nothing is posted
def review_all(d):
    def f(q):
        for it in q["items"]:
            it["caption"] += "\nThis causes pain."
    edit(d, "queue.json", f)
    edit(d, "meta/review_ok.json", lambda ok: [ok.pop(k) for k in list(ok) if k != "note"])
r = run(review_all)
expect("review: all items open -> blocked, nothing posted",
       all(r[p]["action"] == "skip" and r[p]["reason"] == "blocked" for p in r), r)

# 8 disabled platform
r = run(lambda d: edit(d, "platforms.json", lambda p: p["tiktok"].update({"automation_allowed": False})))
expect("tiktok automation_allowed false: skipped", r["tiktok"]["reason"] == "disabled", r)

print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAILED'}")
sys.exit(1 if fails else 0)
