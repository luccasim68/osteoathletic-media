# Osteoathletic - status for ChatGPT, last pre-launch checks (2026-12-09)

Labels: [F] fact, [H] hypothesis, [R] recommendation, [Q] question for ChatGPT.

## 1. Done since 07.12
- [F] Duplicate prevention live: tools/reconcile.py (identity: recorded platform post id first, first line only as fallback, near matches only reported; promotes the surviving copy when Lucca deletes the weaker duplicate; flags same-study topic repeats). posted.json keeps duplicates and deleted ids; never counted as experiment samples.
- [F] Lucca's decisions: double-posting + deleting the weaker copy stays allowed for his own drafts, never for queue reels in experiments; topic repeats in pos 1-60 stay; TikTok "Your brand" only for posts promoting the Test Card/PDF/site.
- [F] E11 prepared (TikTok-only opening test): 7 variant files (pull-back zoom + one 3-word line in 0-1.5 s, rest identical) vs 7 controls, all from the E01 static-cover arm so E11 never mixes with E01. Logged in experiments.json.
- [F] E08 complete: 7 footage arms rendered, 14 reels in one block (pos 60-73), pairs adjacent, A-B/B-A order. Note: E08 tests "real footage opener", not motion alone.
- [F] YouTube pilot passed: OA-512 uploaded once via Windsor (video 7AWmx7haWvI) to channel "Osteoathletic", public, title/description/#Shorts correct; Lucca confirmed logged-out. Early softness = YouTube HD processing.
- [F] vidIQ problem solved: scheduled tasks keep the connectors they were created with. New posting task v2 created with vidIQ attached (trig_01SsjuAPqHmaAHnDaE6TaXqb), full prompt: reconcile before every publish, publish exactly once, TikTok visibility guard, cadence per platform. v2 is DISABLED. Old v1 (no vidIQ) disabled, to be deleted at Go.
- [F] Cadence decided by Lucca: Instagram, TikTok and YouTube daily (queue 220 reels ~ 7 months; pausing allowed).
- [F] Weekly check (Monday 10:13) reads Instagram + TikTok (Windsor tiktok_organic) + YouTube, reconciles manual posts, writes docs/WEEKLY_*.md.
- [F] Swipe additions: neuroglobe (777K; recurring illustrated character scenes beat infographics and podcast clips 5-30x on the same account), skills-ranking carousel (sends ~ likes).

## 2. Launch sequence (waiting for Lucca)
1. Lucca posts his remaining Instagram drafts by hand (caption unchanged; one post per queue reel).
2. Lucca reinstalls Instagram (frees ~35-40 GB; drafts are local and would be lost earlier).
3. Lucca says "Go Automation" -> Claude: enable youtube + tiktok in platforms.json, set v2 to CRON_TZ=Europe/Berlin 30 0 * * *, enable v2, delete v1 (Lucca confirms), run reconcile dry-run first.
4. First 7 days: Claude reports every run; then weekly.

## 3. Known risks / open points
- [F] TikTok via vidIQ: public visibility never verified through the API path (unaudited clients are private-only). Guard: a non-public post is marked failed "tiktok_not_public", no retry, Lucca told immediately.
- [F] Both tasks carry ~18 connectors (Gmail, Stripe, Supabase, Buffer ...). Prompts forbid their use; technically still attached (cannot be detached from here).
- [H] Lucca's double posts (seconds apart, both platforms) may come from Buffer plus manual posting. Buffer is connected to his account.
- [F] Instagram per-reel follows/profile visits are not available via API; weekly report marks them "unavailable" and asks Lucca for Dashboard values.
- [F] Not done (Lucca, no time pressure): domain osteoathletic.co + mailbox hello@, privacy page ManyChat line, connector clean-up.
- [F] Higgsfield credits ~0.6: no new AI images possible; new voiced reels need ElevenLabs (E07 blind test pending). Not needed for the 7-month queue.

## 4. Questions for ChatGPT
- [Q] Anything missing in the launch sequence or the first-week monitoring?
- [Q] Is daily posting on all three platforms from day 1 reasonable for a ~35-follower account, or would you stagger (e.g. YouTube later)?
- [Q] Priority after launch: recurring-character test (needs image budget) vs ranking carousels vs E07 voice test?
