# Osteoathletic - operational readiness (2026-12-07, after ChatGPT review)

Labels: [F] fact, [H] hypothesis, [R] recommendation. Nothing was published, no platform toggle changed, the daily task stays disabled, no website deploy.

## 1. Duplicate prevention - implemented
- [F] tools/reconcile.py (dry run by default). Identity order: recorded platform post id (incl. duplicates) -> exact first line / TikTok caption prefix / YouTube title as fallback -> near matches reported as REVIEW, never applied. Also reports DUPLICATE groups and TOPIC REPEATs (same study author + year, or 3+ shared keywords). Exit 2 = item already live -> do not publish.
- [F] posted.json: duplicates stored as {post_id, posted_utc} under platforms.<p>.duplicates with the note "never counted as experiment samples". Nothing deleted.
- [F] Daily task prompt: step 4.0 now builds live.json from Windsor (full captions, 30 days) and runs reconcile.py before every publish; "publish exactly once"; reports DUPLICATE / TOPIC REPEAT lines. Task remains disabled.
- [F] PLAYBOOK: new sections "Duplicate prevention", "Content strategy guard", "TikTok-only files (E11)".

## 2. Dry reconciliation against live posts (Windsor, 2026-12-07 ~10:30 Berlin; snapshot in analytics/live_posts_2026-12-07.json)
- [F] 44 live posts (Instagram 21, TikTok 23, YouTube 0). 19 matched by post id, 13 by first line (legacy posts), 12 unmatched (manual posts not in the queue: muscle memory, sets, walking after eating, bulging disc, hip flexor etc.).
- [F] 10 duplicate groups: Instagram 3 (5 at-home tests, sleep x3, muscle memory), TikTok 7 (5 at-home tests, walking speed, floor sit-to-stand, sleep, sets, walking after eating, muscle memory). Muscle memory was double-posted today on BOTH platforms (IG 7 s apart, TikTok 17 s apart).
- [H] Same-minute pairs on both platforms point to a double submit in the posting app or two publishing paths running at once, not to the automation (disabled).
- [F] Next queue item OA-512 is NOT live anywhere -> not blocked.
- [F] TOPIC REPEATs in queue pos 1-60 (same study already posted manually 1-2 weeks ago, different video):
  - OA-512 (pos 1) sitting-rising test = Brito, posted as "Floor sit-to-stand" on IG 30.11 and TikTok 01.12 (2x)
  - OA-501 (pos 2) foot-to-back connection = Wilke 2016, same review as the "Back line fascia" post 27.11
  - OA-514 (pos 13) gait speed test = walking speed test posted 28.11 / 30.11
  - OA-521 (pos 18) walk after meals = Buffey 2022, posted as "Walking after eating" 04.12 / 05.12
  - OA-524 (pos 25) one-leg balance test = Araujo 2022, posted 26.11
  - OA-543 (pos 44) chair stand test (CDC 30-s version) vs the 5-chair-stand post 28.11
  - OA-523 (pos 54) diaphragm anchored to the spine - keyword overlap with the fascia post only (weak)
- [R] Decision for Lucca: keep them (new video, new angle, same study), or swap each with a same-pillar, same-opener reel from pos 74+ so E01/E04 stay balanced. Claude does not reorder without approval.

## 3. Content strategy
- [F] No content-plan change. Fascia and sleep logged as follow-up candidates; self-tests logged as an opening/packaging question (0-3 s skip 52-80 % on the self-test posts).

## 4. TikTok opening test E11 - prepared, not started
- [F] 7 TikTok-only variant files in v/tt/ (OA-512 "Try it now.", OA-526 "Worse than smoking?", OA-501 "Foot. Back. Linked.", OA-521 "Walk after eating.", OA-625 "Dizzy in bed?", OA-516 "Weak bones? Lift?", OA-563 "Stretching didn't help."): 0-1.5 s original frames with a 1.10 -> 1.00 pull-back zoom and one centred line, from 1.5 s identical, same audio and length.
- [F] Controls: 7 other E01 static-cover reels (OA-514, 505, 506, 631, 649, 520, 618), so E11 never mixes with the E01 moving-opener arm. queue.json carries tiktok_url for the variants; Instagram and YouTube always get the original.
- [F] Logged in experiments.json E11: hypothesis, arms, KPI (avg watch / duration, full-watch rate; views not a criterion), decision rule, confounders (motion AND text change together), log fields.
- [F] E08 note added: footage changes texture and authenticity, so E08 does not isolate motion.
- [R] If Lucca keeps posting TikTok by hand: post the v/tt file for the 7 variant reels (Claude can send them), the normal file for the rest.

## 5. YouTube pilot - ready, waiting for Go
- [F] Next eligible reel OA-512: not live on any platform; title 75 chars; description has source line, "Association, not causation", #Shorts; file 1080x1920, 44 s (Shorts format).
- [F] Windsor target channel verified: "Osteoathletic" (UCwFXifDg4nyXb-g3_4JyhSg), 0 videos.
- [R] Pilot = technical validation only: upload once, confirm public visibility (logged out), record the video id, then 3-5 more before any YouTube conclusion.

## 6. Automation readiness - NOT ready for Go
Blockers (only Lucca can clear 1-2):
1. Both scheduled tasks still carry 16 connectors (Gmail, Stripe, Supabase, Drive, Calendar, ...) and vidIQ is attached to NEITHER. Needed: daily task = Claude Code Remote + Windsor + vidIQ; weekly task = Claude Code Remote + Windsor (+ vidIQ optional). The prompts restrict usage, but that is not a technical limit.
2. Manual double-posting is still happening (today, both platforms). Find the cause in the posting app before the automation runs in parallel.
3. Topic repeats in pos 1-25 need a keep/swap decision.
4. TikTok automated path (vidIQ, audit status unknown) and YouTube path both unverified -> keep both disabled until each pilot passes.
Remaining duplicate risk with the guard in place: a manual post whose caption was edited AND whose post id is not recorded can slip through (only a REVIEW line); posts older than 30 days are not checked.

## 7. Checks run
validate_queue.py (220 items, 0 errors), preflight on the 7 E11 reels (0 blockers), reconcile.py dry run (exit 0 for OA-512), same-study detector unit check (Buffey 2022 flagged), JSON parse of all data files, platform toggles unchanged (instagram true, youtube false, tiktok false, keyword_cta false), daily task still disabled.

## 8. Lucca's answers (2026-12-07 10:39)
- vidIQ connector connected in his account. [F] Not yet attached to either scheduled task (list_triggers 10:45 shows no vidIQ); task connectors can only be changed in the task settings.
- Double posts are intentional for manual drafts; he deletes the weaker copy. [F] reconcile.py now promotes the surviving copy and records the deleted id. [R] Not for queue reels in experiments, and keep the deleted copy's numbers in the weekly CSV before deleting (delete after the Monday check, or screenshot insights first).
- Topic repeats: keep, no swap.
- [F] Windsor tiktok_organic create_video_post checked as an alternative: private until TikTok approves Windsor's app, no AI-label field -> not usable. TikTok stays manual until vidIQ is attached to the daily task.
