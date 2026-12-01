#!/usr/bin/env python3
"""Score posted reels from an analytics CSV (export via Windsor, never typed by hand).
Score 0-100 = mean percentile rank within this account of:
  reach, 3-second hold (1 - skip_rate), avg watch time, (saves + shares) / reach.
Percentiles only compare our own reels with each other; with few posts they are noisy."""
import csv, sys
from datetime import datetime, timedelta
def pct(vals, v): return 100 * sum(x <= v for x in vals) / len(vals)
def main(path):
    R = list(csv.DictReader(open(path)))
    for r in R:
        for k in ('reach', 'saves', 'shares', 'avg_watch_ms', 'skip_rate'): r[k] = float(r[k])
        r['hold'] = 1 - r['skip_rate']; r['ss'] = (r['saves'] + r['shares']) / max(r['reach'], 1)
    cols = ('reach', 'hold', 'avg_watch_ms', 'ss')
    for r in R: r['score'] = sum(pct([x[c] for x in R], r[c]) for c in cols) / len(cols)
    print(f'{"score":>5} {"reach":>6} {"hold":>5} {"watch":>6} {"sv+sh%":>6}  berlin  line 1')
    for r in sorted(R, key=lambda r: -r['score']):
        t = datetime.strptime(r['posted_utc'], '%Y-%m-%dT%H:%M:%SZ') + timedelta(hours=1)
        print(f'{r["score"]:5.0f} {r["reach"]:6.0f} {r["hold"]:5.0%} {r["avg_watch_ms"]/1000:5.1f}s {100*r["ss"]:5.1f}%  {t:%a %H:%M}  {r["first_line"][:60]}')
    med = sorted(r['reach'] for r in R)[len(R)//2]
    print(f'\nposts {len(R)} | median reach {med:.0f} | median hold {sorted(r["hold"] for r in R)[len(R)//2]:.0%}')
if __name__ == '__main__': main(sys.argv[1])
