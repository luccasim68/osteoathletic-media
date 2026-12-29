#!/usr/bin/env python3
"""Reconcile live platform posts with posted.json and queue.json (dry run by default).

Identity order (strongest first):
  1. platform post id already recorded in posted.json (incl. its duplicates)  -> "by_id"
  2. exact normalised first line (YouTube: title) against queue / posted.json  -> "by_first_line" (fallback)
  3. near-identical first line (similarity >= 0.88)                             -> "review" (never auto-applied)
Topic repeats (same study topic, different wording) are only reported.

Input: --live live.json, a list of {"platform": "instagram|tiktok|youtube", "post_id": str,
       "posted_utc": str, "text": caption or title}. The scheduled tasks build it from Windsor.
Output: report on stdout; --json report.json; --apply writes "manual" entries for by_first_line
       matches into posted.json (never for "review"); duplicates are recorded, never deleted.
Exit code 2 when the next queue item (or --ids) is already live on a target platform: do not publish it.
"""
import argparse, collections, difflib, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOP = set("the a an and or of to in on for your you with what does is are it at by from how can this that after over vs".split())


def norm(s):
    s = (s or "").split("\n")[0]
    s = "".join(ch for ch in s if unicodedata.category(ch)[0] in "LNZP")
    s = re.sub(r"[^\w\s%]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def words(s):
    return {w for w in norm(s).split() if len(w) > 3 and w not in STOP}


def cites(s):
    """Author + year pairs ("Buffey 2022") from a caption, for same-study detection."""
    out = set()
    for m in re.finditer(r"([A-Z][A-Za-z\-]+)(?: et al\.?| & [A-Z][A-Za-z\-]+)?,? [^\n.]{0,60}?((?:19|20)\d\d)", s or ""):
        out.add((m.group(1).lower(), m.group(2)))
    return out


def load(p):
    return json.load(open(os.path.join(ROOT, p)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", required=True)
    ap.add_argument("--platforms", default="instagram,tiktok,youtube")
    ap.add_argument("--ids", help="queue ids to check before publishing (default: pos 1)")
    ap.add_argument("--json")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    live = json.load(open(a.live))
    plats = a.platforms.split(",")
    queue = load("queue.json")["items"]
    posted_doc = load("posted.json")
    posted = posted_doc["posted"]

    # 1. known post ids
    known = {}
    for e in posted:
        for pf, v in e["platforms"].items():
            for pid in [v.get("media_id") or v.get("post_id")] + [d.get("post_id") if isinstance(d, dict) else str(d).split()[0] for d in v.get("duplicates", [])]:
                if pid:
                    known[(pf, str(pid))] = e["id"] or "legacy:" + norm(e["first_line"])[:40]
    qfirst = {norm(i["caption"]): i["id"] for i in queue}
    qtitle = {norm(i.get("yt_title", "")): i["id"] for i in queue}
    pfirst = {}
    for e in posted:
        pfirst.setdefault(norm(e["first_line"]), e["id"] or "legacy:" + norm(e["first_line"])[:40])

    rep = {"by_id": [], "by_first_line": [], "review": [], "unmatched": [], "duplicates": [], "topic_repeats": [], "blocked": []}
    live_by_reel = collections.defaultdict(list)
    for p in live:
        key = (p["platform"], str(p["post_id"]))
        n = norm(p["text"])
        if p["platform"] == "tiktok":  # TikTok captions arrive without line breaks: match on prefix
            for k in list(qfirst) + list(pfirst):
                if len(k) > 20 and n.startswith(k):
                    n = k
                    break
        if key in known:
            rid = known[key]; rep["by_id"].append((p["platform"], p["post_id"], rid))
        else:
            table = qtitle if p["platform"] == "youtube" else qfirst
            rid = table.get(n) or pfirst.get(n)
            if rid:
                rep["by_first_line"].append((p["platform"], p["post_id"], rid))
            else:
                cand = difflib.get_close_matches(n, list(table) + list(pfirst), n=1, cutoff=0.88)
                if cand:
                    rid = table.get(cand[0]) or pfirst.get(cand[0])
                    rep["review"].append((p["platform"], p["post_id"], rid, p["text"].split("\n")[0][:80]))
                    rid = None
                else:
                    rep["unmatched"].append((p["platform"], p["post_id"], p["text"].split("\n")[0][:80]))
        live_by_reel[(p["platform"], rid or "text:" + n[:60])].append(p)

    for (pf, rid), ps in live_by_reel.items():
        if len(ps) > 1:
            rep["duplicates"].append({"platform": pf, "reel": rid, "posts": sorted((x["posted_utc"], str(x["post_id"])) for x in ps)})

    # Lucca deletes the weaker copy of a double post: if a recorded primary id is gone but a
    # recorded duplicate is still live, the surviving copy becomes the primary (--apply only).
    live_ids = {(p["platform"], str(p["post_id"])) for p in live}
    oldest = min((p["posted_utc"] for p in live), default="9999")
    rep["promoted"] = []
    for e in posted:
        for pf, v in e["platforms"].items():
            pid = str(v.get("media_id") or v.get("post_id") or "")
            if not pid or (pf, pid) in live_ids or v.get("posted_utc", "0") < oldest:
                continue
            alive = [d for d in v.get("duplicates", []) if isinstance(d, dict) and (pf, str(d["post_id"])) in live_ids]
            if alive:
                rep["promoted"].append((e["id"], pf, pid, alive[0]["post_id"]))
                if a.apply:
                    v.setdefault("deleted", []).append({"post_id": pid, "posted_utc": v.get("posted_utc")})
                    v["media_id" if pf == "instagram" else "post_id"] = str(alive[0]["post_id"]); v["posted_utc"] = alive[0]["posted_utc"]
                    v["duplicates"] = [d for d in v["duplicates"] if d is not alive[0]]
    for r in rep["promoted"]:
        print("  PRIMARY DELETED, surviving copy promoted", r)

    ids = a.ids.split(",") if a.ids else [queue[0]["id"]]
    matched = {(pf, r) for pf, _, r in rep["by_id"] + rep["by_first_line"]}
    for qid in ids:
        it = next(i for i in queue if i["id"] == qid)
        for pf in plats:
            if (pf, qid) in matched:
                rep["blocked"].append(f"{qid} already live on {pf}")
        src = "\n".join(l for l in it["caption"].split("\n") if l.startswith("📚"))
        for p in live:
            same = cites(src) & cites(p["text"])
            if same and p["platform"] in plats and (p["platform"], qid) not in matched:
                rep["topic_repeats"].append((qid, p["platform"], p["post_id"], p["posted_utc"][:10], ["same study"] + sorted("%s %s" % c for c in same)))
                continue
            ov = words(it["caption"]) & words(p["text"])
            if len(ov) >= 3 and (pf := p["platform"]) in plats and (pf, qid) not in matched:
                rep["topic_repeats"].append((qid, pf, p["post_id"], p["posted_utc"][:10], sorted(ov)[:6]))
    rep["review_ids"] = ids

    print(f"live posts {len(live)} | by_id {len(rep['by_id'])} | by_first_line {len(rep['by_first_line'])} | review {len(rep['review'])} | unmatched {len(rep['unmatched'])} | duplicate groups {len(rep['duplicates'])}")
    for d in rep["duplicates"]:
        print("  DUPLICATE", d["platform"], d["reel"], d["posts"])
    for r in rep["by_first_line"]:
        print("  FALLBACK MATCH (first line)", r)
    for r in rep["review"]:
        print("  REVIEW (near match, not applied)", r)
    for r in rep["topic_repeats"]:
        print("  TOPIC REPEAT", r)
    for b in rep["blocked"]:
        print("  BLOCKED", b)
    if a.json:
        json.dump(rep, open(a.json, "w"), indent=1, ensure_ascii=False, default=str)
    if a.apply and (rep["by_first_line"] or rep["promoted"]):
        byid = {e["id"]: e for e in posted if e["id"]}
        for pf, pid, rid in rep["by_first_line"]:
            if rid.startswith("legacy:") or rid not in [i["id"] for i in queue] + list(byid):
                continue
            src = next(p for p in live if str(p["post_id"]) == str(pid))
            e = byid.get(rid)
            if not e:
                it = next(i for i in queue if i["id"] == rid)
                e = {"id": rid, "first_line": it["caption"].split("\n")[0], "platforms": {}}
                posted.append(e); byid[rid] = e
            slot = e["platforms"].get(pf)
            rec = {"post_id": str(pid), "posted_utc": src["posted_utc"]}
            if slot and slot.get("status") == "published" and slot.get("via") == "buffer" and not (slot.get("media_id") or slot.get("post_id")):
                # posted through Buffer without a platform id: this is that post, not a duplicate
                slot["media_id" if pf == "instagram" else "post_id"] = str(pid)
            elif slot and slot.get("status") == "published":
                slot.setdefault("duplicates", []).append(rec)
            else:
                e["platforms"][pf] = {"status": "published", "media_id" if pf == "instagram" else "post_id": str(pid), "posted_utc": src["posted_utc"], "note": "manual"}
        open(os.path.join(ROOT, "posted.json"), "w").write(json.dumps(posted_doc, indent=1, ensure_ascii=False))
        print("posted.json updated (fallback matches only)")
    sys.exit(2 if rep["blocked"] else 0)


if __name__ == "__main__":
    main()
