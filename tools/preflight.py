#!/usr/bin/env python3
"""Preflight quality gate for queue captions (read-only).

Levels:
  BLOCKER - must be fixed before posting
  REVIEW  - a human (Lucca) decides
  HINT    - style, optional

This is a heuristic linter. It does NOT give scientific approval; a passing
reel is not "fact-checked" by this tool. Fact-check stays a human step.

Usage: python3 tools/preflight.py [--json out.json] [--ids OA-512,OA-513] [--fail-on-blocker]
"""
import json, re, sys, os, subprocess, argparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAUSAL = r"\b(causes?|caused|prevents?|cures?|reverses?|fix(es)?|eliminates?|guarantees?|heals?|adds? \d+ years)\b"
PERSONAL = r"\b(you will (die|live|fall|break|get)|your risk (is|of dying)|you('| ha)ve? (got|have) (osteoporosis|arthritis)|this means you)\b"
THRESH = r"\b(cut-?off|threshold|normal (is|range)|below \d+ (means|is))\b"
OBS_HINT = r"(cohort|observational|association|cross-sectional|linked|associated)"
SAFETY_TOPICS = r"\b(supplement|vitamin|dose|mg|iu\b|medication|drug|injection|cortisone|steroid|surgery|pregnan|osteoporosis)\b"
SAFETY_LINE = r"(talk to your doctor|ask your doctor|check with your doctor|see a doctor|physio|not medical advice)"


def load(p):
    return json.load(open(os.path.join(ROOT, p)))


def bed_tag(path):
    try:
        out = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format_tags=comment",
                              "-of", "default=nw=1:nk=1", path], capture_output=True, text=True, timeout=20).stdout
        return out.strip()
    except Exception:
        return None


def check(it, meta, platforms, check_media):
    f = []
    cap = it.get("caption", "")
    lines = cap.split("\n")
    body = "\n".join(l for l in lines if not l.startswith("📚") and not l.startswith("#"))
    src = next((l for l in lines if l.startswith("📚")), "")
    low = cap.lower()
    add = lambda lvl, code, msg: f.append({"level": lvl, "code": code, "msg": msg})

    # BLOCKERS
    if re.search(r"\d", body) and not src:
        add("BLOCKER", "number_without_source", "digits in caption but no 📚 source line")
    kw = re.findall(r"\bcomment\s+([A-Z]{3,})\b", cap)
    kc = platforms.get("keyword_cta", {})
    for k in kw:
        allowed = kc.get("keywords") or ([kc["keyword"]] if kc.get("keyword") else ["TEST"])
        if k not in allowed:
            add("BLOCKER", "keyword_not_in_manychat", f"'Comment {k}' has no ManyChat automation (allowed: {allowed})")
        elif not kc.get("enabled", False):
            add("REVIEW", "keyword_cta_disabled", f"'Comment {k}' while keyword_cta.enabled=false (fine for manual IG posts only)")
    for fld in ("tiktok_caption", "yt_description"):
        if re.search(r"\bcomment\s+[A-Z]{3,}\b", it.get(fld, "")):
            add("BLOCKER", "keyword_off_instagram", f"keyword CTA in {fld}; ManyChat is Instagram only")
    if "—" in cap or "–" in cap:
        add("BLOCKER", "long_dash", "long dash in caption")
    if check_media:
        tag = bed_tag(os.path.join(ROOT, "v", it["id"] + ".mp4"))
        if tag is not None and "oa_bed_v1" not in tag:
            add("BLOCKER", "no_sound_bed", "video lacks oa_bed_v1 tag")

    # REVIEW
    for m in re.finditer(CAUSAL, body, re.I):
        ctx = body[max(0, m.start() - 25): m.end() + 25].replace("\n", " ")
        if not re.search(r"\b(not|no|doesn't|don't|didn't|can't|won't|never)\b[^.]{0,25}$", body[:m.start()].lower()):
            add("REVIEW", "causal_wording", f"'{m.group(0)}' ... {ctx}")
    if re.search(OBS_HINT, src, re.I) and re.search(CAUSAL, body, re.I):
        add("REVIEW", "causal_on_observational", "causal verb with an observational source")
    if re.search(PERSONAL, body, re.I):
        add("REVIEW", "individual_prediction", "phrase reads like a personal risk prediction")
    if re.search(THRESH, body, re.I):
        add("REVIEW", "threshold_vs_reference", "check: screening cut-off vs study reference value not mixed")
    if re.search(SAFETY_TOPICS, low) and not re.search(SAFETY_LINE, low):
        add("REVIEW", "missing_safety_line", "medical/supplement topic without a 'talk to your doctor' line")
    asks = [l for l in lines if re.match(r"^(📤|💾|💬|🧪|👉|🔁|📌)", l)]
    if len(asks) >= 3:
        add("REVIEW", "too_many_asks", f"{len(asks)} ask lines")
    if src and not re.search(r"\b(19|20)\d{2}\b", src):
        add("REVIEW", "source_without_year", "source line has no year")
    if src and re.search(r"\b(review|meta-analysis|trials)\b", src, re.I) is None and re.search(r"n\s*=", src) is None:
        add("REVIEW", "source_without_n_or_design", "source line names neither n nor a review/meta design")

    # HINTS
    if len(lines[0]) > 125:
        add("HINT", "first_line_long", f"first line {len(lines[0])} chars (>125 is cut)")
    tags = re.findall(r"#\w+", cap)
    if "#osteoathletic" not in [t.lower() for t in tags]:
        add("HINT", "no_brand_tag", "no #osteoathletic")
    if it.get("yt_title") and "#shorts" not in it.get("yt_title", "").lower() + it.get("yt_description", "").lower():
        add("HINT", "yt_no_shorts_tag", "no #Shorts in YouTube title/description (optional, Shorts are detected by format)")
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--ids")
    ap.add_argument("--media", action="store_true", help="also ffprobe local videos for the bed tag")
    ap.add_argument("--fail-on-blocker", action="store_true")
    a = ap.parse_args()
    q = load("queue.json")["items"]
    meta = {r["id"]: r for r in load("meta/reels.json")["reels"]}
    platforms = load("platforms.json")
    if a.ids:
        want = set(a.ids.split(","))
        q = [i for i in q if i["id"] in want]
    res = {}
    for it in q:
        res[it["id"]] = check(it, meta.get(it["id"], {}), platforms, a.media)
    # platform-level checks
    plat = []
    tk = platforms.get("tiktok", {})
    if tk.get("enabled") and tk.get("isAiGenerated") is not True:
        plat.append({"level": "BLOCKER", "code": "tiktok_ai_label", "msg": "TikTok enabled without isAiGenerated=true"})
    cnt = {"BLOCKER": 0, "REVIEW": 0, "HINT": 0}
    codes = {}
    for v in list(res.values()) + [plat]:
        for x in v:
            cnt[x["level"]] += 1
            codes[(x["level"], x["code"])] = codes.get((x["level"], x["code"]), 0) + 1
    print(f"preflight: {len(q)} reels | BLOCKER {cnt['BLOCKER']} | REVIEW {cnt['REVIEW']} | HINT {cnt['HINT']}")
    for (lvl, c), n in sorted(codes.items(), key=lambda x: ("BRH".index(x[0][0][0]), -x[1])):
        print(f"  {lvl:7} {c:28} {n}")
    for p in plat:
        print("  PLATFORM", p)
    if a.json:
        json.dump({"platform": plat, "reels": res}, open(a.json, "w"), indent=1, ensure_ascii=False)
    print("Note: heuristic gate, not a scientific approval.")
    if a.fail_on_blocker and cnt["BLOCKER"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
