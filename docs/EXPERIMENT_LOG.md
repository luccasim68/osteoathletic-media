# Experiment log - osteoathletic

Status 2026-12-06. Source of truth for values: experiments.json + meta/reels.json. Nothing has started: no post since Go (Go not given).

General confounders for ALL experiments on a new account:
- Time trend: reach grows (or not) with account age. Arms must alternate in time, never block A then block B.
- Simultaneous experiments: E01 (opener) and E04 (pillar) share pos 1-28 as a balanced 2x4 design. OK. Never add a third variable in the same window.
- Algorithm noise: a single outlier reel (one share by a big account) can flip a median at n = 7. Report medians and n, never means alone.
- Platform split: decisions are made per platform. Instagram is the decision platform for E01-E09 (the only one with skip_rate via Windsor).

Decision rule (all experiments): no winner below 7 matured reels per arm (age >= 7 days). "Direction" at a median gap >= 15 % with the same sign in both halves of the window. Strategy change only if the pattern repeats in a second round or in 3+ comparable reels.

| ID | Hypothesis | Control | Test | Primary KPI | Window / n | Main confounders | Decision criterion | Status | Gaps |
|---|---|---|---|---|---|---|---|---|---|
| E01 | Moving opener holds more past 3 s | static cover | push-in 0-3.6 s | 3 s hold = 1 - skip_rate (IG) | pos 1-28, 14/14 | E04 in same window (balanced), 3 reels voice unknown | median hold gap >= 15 % both halves | ready | none |
| E02 | Personal line 1 beats science line 1 | science curiosity | personal situation | 3 s hold | 10 matched pairs | needs new voice source | as above | blocked (voice) | no reels built |
| E03 | 25-30 s beats 35-45 s | 35-45 s | 25-30 s, caveat kept | watched share | 10 matched pairs | needs new voice source | as above + shares/reach not worse | blocked (voice) | no reels built |
| E04 | Body tests / connections beat pains / strength | strength_bones_longevity | 3 other pillars | (saves+shares)/reach | pos 1-28, 7 per pillar | topic within pillar, E01 | no pillar winner after one round; needs round 2 | ready | after pos 28 only 1 body_tests reel until pos 57 (see audit) |
| E05 | Motive-matched CTA beats generic | 15 legacy posts | 28-day block | (saves+shares)/reach | not randomized | account age, new captions, bed | descriptive only | weak design | needs a randomized no-CTA arm; do not decide from it |
| E06 | Posting time changes 72 h reach | 00:30 Berlin | 15/18/21 Berlin | reach 72 h | 7 per window | audience country unknown | after E01/E04 | parked | needs 100+ followers for demographics |
| E07 | New TTS voice as good as Fraser | Fraser | ElevenLabs / Google / Azure / OpenAI | blind score (6 criteria) | same 30 s script, 4 voices | Lucca knows Fraser (unblinding) | best voice >= Fraser on intelligibility and trust, cost <= budget | waiting for Lucca | needs scoring sheet: 1-5 per criterion, clips renamed A-D by a script, cost per reel in EUR, retention only after live use |
| E08 | Real-footage opener beats illustration | illustrated | footage 0-2 s | 3 s hold | 7 pairs, pos 61-74 | footage shot in 2 locations (gym lighting vs uni), pair topics matched not identical | pair-wise: footage wins in >= 5 of 7 pairs | ready (rendered + placed 2026-12-06) | none |
| E09 | One ask beats question + ask | two_asks | one_ask | intended action / reach (shares for Send, saves for Save) | pos 29-60, 14/14 (4 non-E09 body_tests reels interleaved 2026-12-06) | mixed target actions (Send vs Save) inside arms | compare within action type; gap >= 15 % | ready | target action must be read per reel: see meta cta_variant + share_motive; comments per reach as guard metric |
| E11 | Motion + one big line in 0-1.5 s holds TikTok viewers longer | 7 static-cover reels, original file | 7 static-cover reels, TikTok-only file (pull-back zoom + 3-word line, 0-1.5 s) | TikTok avg watch / duration, full-watch rate | pos 1-28 (E01 static arm only), 7/7 | variant changes motion AND text; posting time; duplicates | variant >= 15 % better in both halves, >= 7 matured per arm | prepared, not started | TikTok publishing path (vidIQ) unverified |
| E10 | Drone bed raises hold | - | - | - | not run | - | - | decided: bed on all | effect not measurable without a removal test |

## E07 scoring sheet (proposal)

| Clip (blind) | Intelligibility 1x | Science terms | Naturalness | Trust | Consistency (3 clips) | Cost / reel EUR | Minutes / reel |
|---|---|---|---|---|---|---|---|
| A | | | | | | | |

Lucca scores 1-5 without knowing which provider is which. Retention is only measured after a voice is live (E07b), never from the blind test.

## E08 compaction

APPLIED 2026-12-06 (all 14 variants rendered). Move the 14 E08 reels into one block right after the E09 window (now pos 61-74), pairs adjacent, order A-B | B-A | A-B | B-A | A-B | B-A | A-B (A = illustrated, B = footage). Prerequisite: all 7 footage arms rendered (5 clips ready, OA-579 stairs and OA-701 chair missing). Until then the pairs stay where they are.


Note on E08 (2026-12-07): E08 does not isolate motion. Real footage also changes visual texture and perceived authenticity; a footage win means 'real footage opener', not 'motion'.


Priority after launch (2026-12-09): 1) E07 voice blind test, offline, Fraser stays control; 2) ranking carousel as a small labelled batch after the first stable week; 3) recurring-character series after image credits are replenished. E08 and E11 run as placed. E11 is posted only where the TikTok file is used: while TikTok is manual, Lucca posts v/tt files for the 7 variant reels by hand.
