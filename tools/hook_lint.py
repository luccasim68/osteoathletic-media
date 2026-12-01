#!/usr/bin/env python3
"""Cheap, rule-based checks on caption line 1 (the part shown before '... more').
These are heuristics, not a prediction of reach."""
import re, sys
STUDY = re.compile(r'\b(et al\.?|Cochrane|meta-analysis|RCT)\b', re.I)
def lint_hook(first):
    w = []
    text = re.sub(r'^[^\w]+', '', first)          # strip leading emoji
    words = text.split()
    if len(text) > 125: w.append(f'line 1 is {len(text)} chars; Instagram cuts at ~125')
    if len(words) < 4: w.append('line 1 under 4 words')
    if STUDY.search(text): w.append('study name/design in line 1 (move to source line)')
    if text.lower().startswith(('in this video', 'did you know', 'here is', "here's")):
        w.append('generic opener')
    return w
if __name__ == '__main__':
    for line in sys.stdin:
        print(line.strip()[:60], '->', lint_hook(line.strip()) or 'ok')
