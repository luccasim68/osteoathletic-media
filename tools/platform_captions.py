#!/usr/bin/env python3
"""Add platform-native text to every queue item (idempotent, keeps the Instagram caption untouched).
tiktok_caption: hook + result + source + follow CTA + hashtags (no emoji lines, shorter).
yt_title: hook without emoji, <= 100 chars.  yt_description: result + source + CTA + #Shorts + hashtags."""
import json, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMO = re.compile(r'^[^\w(]+')
def parts(cap):
    blocks = [b.strip() for b in cap.split('\n\n') if b.strip()]
    tags = re.findall(r'#\w+', blocks[-1]) if blocks[-1].startswith('#') else []
    body = [b for b in blocks if not b.startswith('#')]
    hook = EMO.sub('', body[0].split('\n')[0]).strip()
    result = EMO.sub('', body[1]).strip() if len(body) > 1 and not body[1].startswith(('💬', '📚')) else ''
    src = next((EMO.sub('', b).replace('Source: ', '').strip() for b in body if b.startswith('📚')), '')
    q = next((EMO.sub('', b).strip() for b in body if b.startswith('💬')), '')
    return hook, result, src, q, tags
def main():
    p = os.path.join(ROOT, 'queue.json'); Q = json.load(open(p))
    for it in Q['items']:
        hook, result, src, q, tags = parts(it['caption'])
        tt_tags = (tags[:4] + ['#healthtok'])[:5] if '#healthtok' not in tags else tags[:5]
        it['tiktok_caption'] = '\n\n'.join(x for x in [hook, result, q, 'Source: ' + src if src else '', 'Follow for one study a day on strength, bones and longevity after 40.', ' '.join(tt_tags)] if x)
        t = hook if len(hook) <= 100 else hook[:97].rsplit(' ', 1)[0] + '...'
        it['yt_title'] = t
        it['yt_description'] = '\n\n'.join(x for x in [result, q, 'Source: ' + src if src else '', 'Not medical advice. One study a day on strength, bones, joints and longevity after 40. Subscribe for the next one.', '#Shorts ' + ' '.join(tags[:4])] if x)
    json.dump(Q, open(p, 'w'), ensure_ascii=False, indent=1)
    print('ok', len(Q['items']))
if __name__ == '__main__': main()
