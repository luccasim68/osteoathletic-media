#!/usr/bin/env python3
"""Posting gate: decides, per platform, what tonight's run may do (read-only).

The posting run MUST call this before publishing and may only publish where
action == "post", with exactly the item id given. Everything else is a skip.

Rules (in order, per platform instagram, youtube, tiktok):
  disabled      platforms.json <p>.enabled is not true (tiktok: also automation_allowed)
  halted        halt.json halted has an entry for <p>            (kill switch)
  recovery      posted.json has a "publishing" or "uncertain" entry for <p>
  pilot_wait    tiktok via buffer: automated tiktok posts exist, none has verified_by_lucca true
  pause_day     every_n_days N > 1 and last post < N*24-4 h ago
  empty         no queue item left that is not yet published/publishing/uncertain/failed on <p>
  blocked       every open item has a preflight BLOCKER, or a REVIEW not cleared in meta/review_ok.json
  post          -> publish exactly this item on this platform, once

An item with an open finding is never published. It is passed over (listed in "passed_over") and keeps its
place in the queue; the next clean item is posted, so one open review cannot stop the daily posting.

Platforms are independent: a failure or halt on one never changes what the
others do, and an item already published on a platform is never picked again
for that platform.

Usage: python3 tools/plan_run.py [--json out.json] [--now 2026-12-16T00:30:00Z]
Env OAM_ROOT overrides the repo root (used by tests/test_plan_run.py).
"""
import argparse, datetime as dt, json, os, sys

ROOT = os.environ.get("OAM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import preflight  # noqa: E402

ORDER = ["instagram", "youtube", "tiktok"]
DONE = {"published", "publishing", "uncertain", "failed"}


def load(p, default=None):
    path = os.path.join(ROOT, p)
    if not os.path.exists(path):
        return default
    return json.load(open(path))


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def plan(now):
    q = load("queue.json")["items"]
    posted = load("posted.json", {"posted": []})["posted"]
    platforms = load("platforms.json")
    halted = (load("halt.json", {}) or {}).get("halted", {}) or {}
    review_ok = load("meta/review_ok.json", {}) or {}
    meta = {r["id"]: r for r in (load("meta/reels.json", {"reels": []}) or {"reels": []})["reels"]}
    by_id = {e["id"]: e for e in posted}
    out = {}
    for p in ORDER:
        cfg = platforms.get(p, {})
        if cfg.get("enabled") is not True or (p == "tiktok" and cfg.get("automation_allowed") is not True):
            out[p] = {"action": "skip", "reason": "disabled"}
            continue
        if p in halted:
            out[p] = {"action": "skip", "reason": "halted", "detail": halted[p]}
            continue
        open_ = [e["id"] for e in posted if e.get("platforms", {}).get(p, {}).get("status") in ("publishing", "uncertain")]
        if open_:
            out[p] = {"action": "skip", "reason": "recovery", "detail": open_}
            continue
        if p == "tiktok" and cfg.get("via") == "buffer":
            # Only the first automated TikTok post is a pilot: once Lucca has verified
            # one Buffer post, later posts do not wait (PLAYBOOK: "first automated TikTok post").
            buf = [e for e in posted
                   if e.get("platforms", {}).get("tiktok", {}).get("via") == "buffer"
                   and e["platforms"]["tiktok"].get("status") == "published"]
            pend = [e["id"] for e in buf if e["platforms"]["tiktok"].get("verified_by_lucca") is not True]
            if pend and not any(e["platforms"]["tiktok"].get("verified_by_lucca") is True for e in buf):
                out[p] = {"action": "skip", "reason": "pilot_wait", "detail": pend}
                continue
        n = int(cfg.get("every_n_days") or 1)
        if n > 1:
            times = [ts(e["platforms"][p]["posted_utc"]) for e in posted
                     if e.get("platforms", {}).get(p, {}).get("posted_utc")]
            if times and now - max(times) < dt.timedelta(hours=n * 24 - 4):
                out[p] = {"action": "skip", "reason": "pause_day"}
                continue
        open_items = [it for it in q
                      if by_id.get(it["id"], {}).get("platforms", {}).get(p, {}).get("status") not in DONE]
        if not open_items:
            out[p] = {"action": "skip", "reason": "empty"}
            continue
        passed = []
        for item in open_items:
            findings = preflight.check(item, meta.get(item["id"], {}), platforms, False)
            cleared = set(review_ok.get(item["id"], {}).get("codes", []))
            bad = [f for f in findings if f["level"] == "BLOCKER" or (f["level"] == "REVIEW" and f["code"] not in cleared)]
            if not bad:
                out[p] = {"action": "post", "item": item["id"], "pos": item["pos"]}
                break
            passed.append({"item": item["id"], "findings": sorted({f"{f['level']} {f['code']}" for f in bad})})
        else:
            out[p] = {"action": "skip", "reason": "blocked", "item": passed[0]["item"], "detail": passed[0]["findings"]}
        if passed:
            out[p]["passed_over"] = passed
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--now")
    a = ap.parse_args()
    now = ts(a.now) if a.now else dt.datetime.now(dt.timezone.utc)
    res = plan(now)
    for p in ORDER:
        r = res[p]
        print(f"{p:10} {r['action']:5} {r.get('item', '-'):7} {r.get('reason', '')} {r.get('detail', '')}"
              + (f" passed over: {', '.join(x['item'] for x in r['passed_over'])}" if r.get("passed_over") else ""))
    if a.json:
        json.dump(res, open(a.json, "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
