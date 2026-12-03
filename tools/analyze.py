#!/usr/bin/env python3
"""Score posted reels from a Windsor analytics CSV (never typed by hand).
Usage: analyze.py analytics/ig_posts_YYYY-MM-DD.csv [--min-age-days 3]
Header: media_id,posted_utc,first_line,reach,views,saves,shares,likes,comments,avg_watch_ms,skip_rate[,profile_visits,follows]
Four internal diagnostic scores (0-100, percentile ranks within this CSV; NOT Instagram's algorithm):
  Retention 30 %  = 3-second hold (1 - skip_rate) and watched share of the reel (avg_watch / duration)
  Distribution 25 % = reach and shares per reach
  Value 25 %      = saves per reach
  Conversion 20 % = follows per reach (only when the column has data; otherwise weight moves to the other three)
Joins meta/reels.json via posted.json (media_id -> OA id) to compare pillars, openers, voices, hook types by MEDIAN.
Posts younger than --min-age-days are listed but left out of comparisons."""
import csv, json, os, sys, statistics as st
from datetime import datetime, timedelta, timezone
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def pct(vals, v): return 100 * sum(x <= v for x in vals) / len(vals)
def num(r, k):
    try: return float(r.get(k, '') or 'nan')
    except ValueError: return float('nan')
def main(path, min_age=3):
    R = list(csv.DictReader(open(path)))
    asof = datetime.strptime(os.path.basename(path)[-14:-4], '%Y-%m-%d').replace(tzinfo=timezone.utc) if path[-14:-4].count('-') == 2 else datetime.now(timezone.utc)
    posted = json.load(open(os.path.join(ROOT, 'posted.json')))['posted']
    mid2id = {v.get('media_id'): e.get('id') for e in posted for k, v in e.get('platforms', {}).items() if k == 'instagram'}
    meta = {m['id']: m for m in json.load(open(os.path.join(ROOT, 'meta/reels.json')))['reels']} if os.path.exists(os.path.join(ROOT, 'meta/reels.json')) else {}
    for r in R:
        for k in ('reach', 'saves', 'shares', 'avg_watch_ms', 'skip_rate', 'follows'): r[k] = num(r, k)
        r['id'] = mid2id.get(r['media_id']); m = meta.get(r['id'], {})
        r['pillar'] = m.get('pillar', 'legacy'); r['opener'] = m.get('opener', 'static_cover'); r['voice'] = m.get('voice', '?'); r['hook_type'] = m.get('hook_type', '?')
        dur = m.get('duration_s') or 40.0
        r['hold'] = 1 - r['skip_rate']; r['watch_frac'] = r['avg_watch_ms'] / 1000 / dur
        rc = max(r['reach'], 1); r['shr'] = r['shares'] / rc; r['svr'] = r['saves'] / rc; r['fol'] = r['follows'] / rc
        t = datetime.strptime(r['posted_utc'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
        r['age_d'] = (asof - t).total_seconds() / 86400; r['berlin'] = t + timedelta(hours=1)
    has_conv = any(r['fol'] == r['fol'] for r in R)
    col = lambda k: [x[k] for x in R if x[k] == x[k]]
    for r in R:
        r['S_ret'] = (pct(col('hold'), r['hold']) + pct(col('watch_frac'), r['watch_frac'])) / 2
        r['S_dis'] = (pct(col('reach'), r['reach']) + pct(col('shr'), r['shr'])) / 2
        r['S_val'] = pct(col('svr'), r['svr'])
        r['S_con'] = pct(col('fol'), r['fol']) if has_conv and r['fol'] == r['fol'] else None
        w = (0.30, 0.25, 0.25, 0.20) if r['S_con'] is not None else (0.375, 0.3125, 0.3125, 0)
        r['score'] = w[0]*r['S_ret'] + w[1]*r['S_dis'] + w[2]*r['S_val'] + w[3]*(r['S_con'] or 0)
    print(f'{"score":>5} {"ret":>4} {"dis":>4} {"val":>4} {"reach":>6} {"hold":>5} {"watch":>6} {"sv%":>5} {"sh%":>5}  {"id":7} {"pillar":12} {"opener":8} berlin')
    for r in sorted(R, key=lambda r: -r['score']):
        young = ' (young)' if r['age_d'] < min_age else ''
        print(f'{r["score"]:5.0f} {r["S_ret"]:4.0f} {r["S_dis"]:4.0f} {r["S_val"]:4.0f} {r["reach"]:6.0f} {r["hold"]:5.0%} {r["avg_watch_ms"]/1000:5.1f}s {100*r["svr"]:5.1f} {100*r["shr"]:5.1f}  {str(r["id"] or "legacy"):7} {r["pillar"][:12]:12} {r["opener"][:8]:8} {r["berlin"]:%a %H:%M}{young}  {r["first_line"][:40]}')
    old = [r for r in R if r['age_d'] >= min_age]
    print(f'\nposts {len(R)} (comparable, >= {min_age} d old: {len(old)}) | median reach {st.median(col("reach")):.0f} | median hold {st.median(col("hold")):.0%} | conversion data: {"yes" if has_conv else "no (reels give no per-post follows via the API)"}')
    for g in ('pillar', 'opener', 'voice', 'hook_type'):
        groups = {}
        for r in old: groups.setdefault(r[g], []).append(r)
        if len(groups) < 2: continue
        print(f'\nby {g} (median, n):')
        for k, v in sorted(groups.items(), key=lambda kv: -st.median(x['score'] for x in kv[1])):
            flag = '' if len(v) >= 3 else '  <- n<3, no conclusion'
            rest = sorted(v, key=lambda x: -x['reach'])[1:] or v
            print(f'  {k:26} n={len(v):2}  median reach without top reel {st.median(x["reach"] for x in rest):5.0f} |', end='')
            print(f'  score {st.median(x["score"] for x in v):4.0f}  hold {st.median(x["hold"] for x in v):4.0%}  reach {st.median(x["reach"] for x in v):5.0f}  saves+shares/reach {100*st.median(x["svr"]+x["shr"] for x in v):4.1f}%{flag}')
if __name__ == '__main__':
    a = sys.argv[1:]; ma = 3
    if '--min-age-days' in a: i = a.index('--min-age-days'); ma = float(a[i+1]); del a[i:i+2]
    main(a[0], ma)
