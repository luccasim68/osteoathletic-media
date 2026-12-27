#!/usr/bin/env python3
"""Validate queue.json before anything is posted.
Hard errors (exit 1): schema, duplicate id/url/first line, >5 hashtags,
long dashes, caption >2200 chars, missing video file, already-posted id.
Warnings: hook lint (see tools/hook_lint.py)."""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from hook_lint import lint_hook

BASE = 'https://luccasim68.github.io/osteoathletic-media/v/'
def main():
    q = json.load(open(os.path.join(ROOT, 'queue.json')))
    items = q.get('items')
    errs, warns = [], []
    if not isinstance(items, list) or not items:
        print('ERROR queue.items missing or empty'); return 1
    pp = os.path.join(ROOT, 'posted.json')
    log = json.load(open(pp)).get('posted', []) if os.path.exists(pp) else []
    posted = {e['id']: e for e in log if e.get('id')}
    plat = json.load(open(os.path.join(ROOT, 'platforms.json')))
    enabled = [k for k, v in plat.items() if isinstance(v, dict) and v.get('enabled')]
    seen = {'id': {}, 'url': {}, 'first': {}}
    # use the git index so this also works in a sparse checkout
    tracked = set(subprocess.run(['git', '-C', ROOT, 'ls-files', 'v/'], capture_output=True, text=True).stdout.split())
    posted_first = {e.get('first_line', '').lower() for e in log if e.get('platforms', {}).get('instagram', {}).get('status') in ('published', 'publishing')}
    for e in log:
        for k, v in e.get('platforms', {}).items():
            if v.get('status') not in ('publishing', 'published', 'failed'): errs.append(f'posted {e.get("id")}: bad status {v.get("status")} on {k}')
            if v.get('status') == 'publishing': warns.append(f'posted {e.get("id")}: {k} still publishing, verify live before any retry')
    for i, it in enumerate(items):
        tag = it.get('id', f'#{i}')
        for k in ('pos', 'id', 'url', 'caption'):
            if k not in it: errs.append(f'{tag}: missing key {k}')
        if errs and errs[-1].startswith(tag): continue
        if it['pos'] != i + 1: errs.append(f'{tag}: pos {it["pos"]} != {i+1}')
        if not re.fullmatch(r'OA-\d{3}', it['id']): errs.append(f'{tag}: bad id')
        if it['url'] != BASE + it['id'] + '.mp4': errs.append(f'{tag}: url does not match id')
        cap = it['caption']
        first = cap.split('\n', 1)[0].strip()
        for k, v in (('id', it['id']), ('url', it['url']), ('first', first.lower())):
            if v in seen[k]: errs.append(f'{tag}: duplicate {k} (also {seen[k][v]})')
            seen[k][v] = tag
        tags = re.findall(r'#\w+', cap)
        if len(tags) > 5: errs.append(f'{tag}: {len(tags)} hashtags (max 5)')
        if len(set(tags)) != len(tags): errs.append(f'{tag}: repeated hashtag')
        if re.search('[–—]', cap): errs.append(f'{tag}: long dash in caption')
        if len(cap) > 2200: errs.append(f'{tag}: caption {len(cap)} chars (max 2200)')
        if f'v/{it["id"]}.mp4' not in tracked:
            errs.append(f'{tag}: v/{it["id"]}.mp4 not in repo')
        if 'tiktok_url' in it:
            if it['tiktok_url'] != BASE + 'tt/' + it['id'] + '.mp4': errs.append(f'{tag}: tiktok_url does not match id')
            if f'v/tt/{it["id"]}.mp4' not in tracked: errs.append(f'{tag}: v/tt/{it["id"]}.mp4 not in repo')
        if first.lower() in posted_first and it['id'] not in posted:
            errs.append(f'{tag}: same caption line 1 already posted on Instagram')
        for k in ('tiktok_caption', 'yt_title', 'yt_description'):
            if k not in it: warns.append(f'{tag}: missing {k}')
        if len(it.get('yt_title', '')) > 100: errs.append(f'{tag}: yt_title over 100 chars')
        if re.search('[\u2013\u2014]', it.get('tiktok_caption', '') + it.get('yt_description', '')): errs.append(f'{tag}: long dash in platform text')
        if it['id'] in posted:
            st = posted[it['id']].get('platforms', {})
            if enabled and all(st.get(k, {}).get('status') == 'published' for k in enabled):
                # Mid-run commits of the posting task have this state for a few minutes;
                # CI runs on every push, so there it is only a warning (--ci).
                (warns if '--ci' in sys.argv else errs).append(f'{tag}: published on all enabled platforms, remove from queue')
        for w in lint_hook(first): warns.append(f'{tag}: {w}')
    for e in errs: print('ERROR', e)
    for w in warns[:40]: print('WARN ', w)
    if len(warns) > 40: print(f'WARN  ... {len(warns)-40} more')
    print(f'{len(items)} items, {len(errs)} errors, {len(warns)} warnings')
    return 1 if errs else 0
if __name__ == '__main__': sys.exit(main())
