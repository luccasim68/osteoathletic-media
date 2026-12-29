# osteoathletic playbook

Living rules for the reel pipeline. Facts, hypotheses and recommendations are labelled. Scientific integrity overrides every growth goal: a weaker but accurate reel beats a misleading viral one.

## Files
| Path | What it is |
|---|---|
| `v/OA-NNN.mp4` | Final reels, served by GitHub Pages at `https://luccasim68.github.io/osteoathletic-media/v/OA-NNN.mp4` |
| `queue.json` | Posting order. Per item: `caption` (Instagram), `tiktok_caption`, `yt_title`, `yt_description` |
| `posted.json` | Publishing log with a status per platform (`publishing` / `published` / `failed`) and the platform post id |
| `platforms.json` | Which platforms the daily run publishes to, and how (Windsor or vidIQ, account ids) |
| `meta/reels.json` | Per reel: pillar, share motive, story shape, hook type, voice, duration, opener variant, experiments |
| `experiments.json` | Experiment register E01-E07 (hypothesis, control, test, KPI, sample, result, decision) |
| `analytics/*.csv` | Raw per-reel exports from Windsor (never typed by hand, never rewritten) |
| `tools/validate_queue.py` | Hard checks before posting. Runs in CI on every push |
| `tools/hook_lint.py` | Rule-based warnings on caption line 1 |
| `tools/platform_captions.py` | Builds TikTok and YouTube text from the Instagram caption |
| `tools/opener.sh` | Moving opening: frame 0 = cover, push-in 0-3 s, ease back by 3.6 s |
| `tools/analyze.py` | 4 diagnostic scores per reel + medians by pillar, opener, voice, hook type |
| `engine/` | Code backup of the render engine. No media, no secrets |

## Go procedure (agreed 2026-12-02, after ChatGPT review; launch order updated 2026-12-03)
0. Before the pilot, in this order: (a) profile link + bio set (Netlify URL until osteoathletic.co is live, pointing straight to /5-test-card, PDF reachable without email); (b) ManyChat "TEST" tested end to end with a real comment: public reply + DM 1 actually delivers the PDF link; (c) domain + email live, then bio link, canonical, sitemap and PDF path checked once. Reels with "Comment TEST" (OA-724) only after (b) passes.
1. Pilot: after Lucca's Go, the daily task is fired ONCE manually: one reel (queue position 1) to Instagram, YouTube Shorts and TikTok, same reel on all three.
2. Acceptance (a system test, not a reach test), all must pass:
   - public and on the right account on each platform;
   - YouTube shows it as a Short;
   - video, caption, title and visibility correct;
   - post id and status stored in posted.json per platform;
   - a failure on one platform did not touch the others' status;
   - push messages match the real live state;
   - queue.json changed only after all enabled platforms were published;
   - per platform (added 2026-12-05): cover and format right; TikTok shows the AI-generated label and is PUBLIC (vidIQ's TikTok client must be allowed to post public, otherwise TikTok forces private); YouTube has no Content ID claim and the sound plays; Instagram comments and the TEST DM work under the post.
3. Only if all three pass: switch the daily 00:30 schedule on for a controlled first phase of 7 days. If one fails: fix only that platform's status, never reset the queue.
4. Days 1-14: manual content spot check of every posted reel (source and number match the reel; relative risk not shown as a personal prediction; screening threshold and study reference not mixed; CTA and DM work; the viewer knows what to do with it). After day 7: read the real data before any further experiment roll-out or format change.

### Technical go-check (status 2026-12-05)
- Final status verified after every upload, not just the API answer: yes (step 4c/4d of the run, posted.json per platform).
- Duplicate guard across restarts and failed runs: yes (status "publishing" is committed before the API call; recovery checks live state first).
- Errors (token expired, rate limit, platform error): no blind retry; wait 10 min, verify live, retry once, then "failed".
- Schedule: CRON_TZ=Europe/Berlin 30 0 * * *, so daylight saving time is handled by the scheduler.
- Stop switch: Lucca says "stop" (or disables the scheduled task in the app); queue.json and posted.json are untouched by stopping.
- Secrets: none in the repo; platforms are reached through the Windsor and vidIQ connectors only.

### Sound (2026-12-06)
Every reel carries the osteoathletic drone bed (own synthesised sound, no licence, no Content ID risk), -10.8 dB under the voice, final -14 LUFS, file tag oa_bed_v1. New reels and One Chart reels get the same bed. No health claims about the sound itself.

### Queue is a reserve, not a 223-day commitment
The 223 reels are a production buffer. After the first 7 and 28 days the data decides what keeps running, gets reordered or gets dropped.

## Posting run (daily, 00:30 Berlin, only after Lucca's Go)
Idempotent by design: a reel is never published twice on the same platform.
1. `python3 tools/validate_queue.py` must exit 0. If not: stop, report, post nothing.
2. Recovery first: any platform entry with status `publishing` is checked live (Instagram via Windsor get_data, TikTok via vidIQ vidiq_social_post_status, YouTube via Windsor get_data on the youtube connector). Live -> `published` with post id. Not live -> `failed`. Never re-publish without this check.
3. For each enabled platform (instagram, tiktok, youtube): take the first queue item not yet published there.
4. Write status `publishing` to posted.json, commit and push BEFORE calling the platform. If the push fails, do not publish. This is what prevents a double post when a run dies after a successful upload.
5. Publish: Instagram via Windsor `create_video_post`; YouTube Shorts via Windsor `upload_video` (public, category 27 Education, not made for kids); TikTok via vidIQ (`vidiq_video_upload` from the Pages URL, then `vidiq_social_post_draft_create` + `vidiq_social_post_publish`, with the creator settings stored in platforms.json).
6. Success -> `published` + post id. Error -> wait 10 min, verify live, retry once, else `failed` with the error (no secrets). Commit after each platform.
7. An item leaves queue.json only when it is published on every enabled platform.

Status 2026-12-02: Buffer dropped (did not work for Lucca). TikTok connected in vidIQ (canPublish true); the three creator settings still need Lucca's answer. YouTube must be connected in Windsor (Brand Account). Each platform switches on with `enabled: true` only after Lucca's Go.

## Final pre-launch decisions (2026-12-09, ChatGPT review, applied)
1. TikTok automation OFF (platforms.json tiktok.automation_allowed=false). TikTok stays manual until vidIQ confirms in writing that its integration is audited/approved for public Direct Post and fits this use. No workaround.
2. Hard gate: each scheduled task carries only the connectors it needs (posting: Claude Code Remote + Windsor; weekly: Claude Code Remote + Windsor). A prompt that forbids a connector does not remove the permission. If the task settings cannot remove them, the task stays disabled.
3. Launch order: Lucca finishes + verifies his drafts (compare with queue/posted.json, captions unchanged) -> Instagram reinstall -> final reconciliation dry run -> Go -> Instagram + YouTube daily.
4. First 7 days: report every run (queue id, platform, status, post id, public URL, visibility, reconciliation result, connector/permission issues). No blind retry of an uncertain publish. Stop conditions write halt.json and stop that platform until Lucca clears it.
5. Day 7: review operational reliability separately from content; no content winners from one week; E08 and E11 stay in place with their controls.
6. Experiment priority after launch: E07 voice blind test (offline) -> ranking carousel, limited batch after the first stable week -> recurring-character series after image credits. No queue change for these without documenting it.

## Launch status (2026-12-08)
- YouTube pilot passed (OA-512, 7AWmx7haWvI). Cadence: Instagram, TikTok, YouTube daily.
- Automation waits for Lucca: first he uploads his remaining Instagram drafts by hand, reinstalls Instagram to free storage, then gives Go. On Go: enable youtube + tiktok in platforms.json, set task v2 (trig_01KQEkeA2S1PfFcYLBj2jjwc (live 2026-12-09; v1-v3 retired)) to CRON_TZ=Europe/Berlin 30 0 * * *, enable it, delete the old task v1 (trig_01FyBvfCkt5d5Scgg7jDGpCs) with Lucca's confirmation.

## Duplicate prevention (2026-12-07, after ChatGPT review)
- One publish per reel per platform. Never call a publish action twice; on error verify live before any retry.
- Identity order: (1) platform post id recorded in posted.json, incl. its duplicates; (2) exact first line (YouTube: title, TikTok: caption prefix) as fallback only; (3) near matches are reported for review, never applied.
- Before every scheduled publish: build live.json from Windsor (instagram, tiktok_organic, youtube; last 30 days, full captions) and run `python3 tools/reconcile.py --live live.json --ids <next id> --platforms <enabled>`. Exit 2 = already live: do not publish, record it.
- Duplicates are recorded under platforms.<p>.duplicates (post id + time), never deleted, never counted as experiment samples.
- Same-study repeats (same author + year already live, different video) are reported as TOPIC REPEAT. They are allowed but Lucca decides; the posting run never reorders the queue by itself.
- Manual posting: paste the caption from queue.json unchanged, then tell Claude or let the Monday check reconcile.
- Lucca's manual double-post practice (decided 2026-12-07): for his own drafts he may post twice and delete the weaker copy. reconcile.py then promotes the surviving copy to primary and keeps the deleted id under "deleted". Never for queue reels in a running experiment (E01, E04, E08, E09, E11) and never by the automation: one publish per reel per platform.
- Topic repeats in pos 1-60 (OA-512, 501, 514, 521, 524, 543) stay in place (Lucca 2026-12-07: allowed, no swap).
- TikTok path: Windsor tiktok_organic cannot be used for publishing (posts stay private until TikTok approves Windsor's app, no AI-label field, verified URL domains only). Automated TikTok needs vidIQ attached to the daily task; until then TikTok is posted by hand.

## Content strategy guard (2026-12-07)
- No change to the content plan from the current samples (Instagram n = 9 matured, TikTok n = 8).
- Fascia and sleep are follow-up candidates, not winners. Self-test reels are an opening/packaging question (high skip at 0-3 s), not proof the format fails.

## TikTok-only files (E11)
- A queue item may carry tiktok_url (v/tt/OA-xxx.mp4). TikTok posts that file; Instagram and YouTube always post url.

## Caption rules (hard, enforced by the validator)
- Max 5 hashtags, no repeats, only "-" (no long dashes, also in TikTok/YouTube text), max 2200 chars, unique line 1, YouTube title max 100 chars.
- Line 1: hook with search words, max 125 chars, target about 60. Line 2: the concrete study result. Then comment question, source + caveat, CTA, hashtags.
- CTA follows the share motive in meta/reels.json, not a rotation:
  - body_tests -> `try_it`: "🧪 Try it today. Then send it to ..."
  - pain_treatment_truths and body_connections -> `send_to_someone`: "📤 Send this to ..."
  - strength_bones_longevity -> `save_for_later`: "💾 Save this. Then send it to ..."
- No poll references (the API cannot add poll stickers).

## Content pillars (set 2026-12-02)
| Pillar | In queue | Share motive |
|---|---|---|
| body_tests (self-tests, your numbers) | 14 | try it |
| body_connections (surprising links: fascia, brain, sleep, metabolism) | 39 | remember / send |
| pain_treatment_truths (shots, surgery, myths about pain) | 72 | send to someone |
| strength_bones_longevity | 98 | save |

The queue starts with 28 days of 7 reels per pillar in rotation (experiment E04). The 40/35/25 mix ChatGPT suggested is a hypothesis. The current stock cannot fill it (only 14 tests), so the next batch has to be weighted toward the winners of E04.
Rule for every new idea: answer "Why would someone send this to another person?" If there is no concrete answer, rework the idea.

## First three seconds
Fact: the old reels show a static cover for 1.6 s and the same still scene until about 4.7 s. 49-80 % of viewers leave within 3 s (median hold 36 %, 15 legacy posts).
- Frame 0 stays the cover (Lucca's rule 28.11.2026: thumbnail = first frame).
- From frame 1 the picture moves: push-in to 110 % by 3.0 s, back to 100 % by 3.6 s (`tools/opener.sh`). Audio untouched, no sounds added.
- The first second must work muted: the headline in the cover carries the hook.
- Two separate gates before voicing a new reel:
  - Hook score (7 criteria x 0-2, ship at 10/14): attention, curiosity, clarity, emotional relevance, audience relevance, credibility, retention.
  - Visual stop score (5 x 0-2, ship at 7/10): readable in 0.5 s, interesting muted, movement or contrast in frame 1, personal relevance, opens a visual question.
- New batches: the first 3 s are their own unit: surprise, then personal relevance, then the open question. Keep the key number at beat 3 or later and the caveat right after the payoff.

## The queue is a learning window, not a fixed plan
223 reels last about 7 months at one a day only if they keep fitting. After 30-50 posts, reorder, rework or drop reels when the data says a format or pillar does not work. Nothing in the queue is sacred.

## Experiments
See experiments.json. Running from the first post after the Go: E01 (moving vs static opener, queue positions 1-28, balanced 4/3 per pillar) and E04 (pillars). One variable at a time. A rule changes only when the pattern repeats in 3+ comparable reels. No duplicate public posts for testing. Trial Reels are not available below 1,000 followers (Windsor error seen 2026-12-01).

## Performance loop (Monday 10:13 Berlin, scheduled task)
1. Export the last 14 days of per-reel metrics from Windsor to `analytics/ig_posts_YYYY-MM-DD.csv`.
2. `python3 tools/analyze.py analytics/<file>.csv` gives 4 scores (internal diagnostic weights, not Instagram's): Retention 30 %, Distribution 25 %, Value 25 %, Conversion 20 %. Posts under 3 days old are excluded from comparisons.
3. Every comparison reports n per group and the median with and without the single best reel (outlier check). Platforms are read separately: a strong Instagram reel is not automatically a strong Short or TikTok.
4. Conversion is measured as a funnel, not as follows per post: social reach -> profile visits -> link clicks / website visits -> 5-Test Card signups -> confirmed (double opt-in) -> product interest. Fact: Instagram's API gives no per-reel follows or profile visits for reels. Conversion is tracked at account level (follower count per day; the per-day new-follower metric only unlocks at 100 followers).
5. Update experiments.json, then report 8 lines max with one decision.

## Batch 9 plan (test mix, not a rule)
- What If 30-day series 35 %, self-tests 35 %, surprising body connections 20 %, other shapes 10 %.
- Rule 1: the first second works without the voice (muted viewer understands the hook).
- Rule 2: every episode has its own visual idea, not the same animation with another number. Reason: YouTube's inauthentic-content policy targets mass-produced, template-driven videos; this is also a monetization risk.
- Length test 25-30 s (E03). Note: TikTok Creator Rewards only pays for videos over 1 minute, so longer TikTok originals are a separate, later format.
- Voice: blind test Fraser (ElevenLabs direct) vs 2 alternatives on the same 30-s script before any subscription (E07).

## Conversion and money (recommendation)
- Positioning line: "Evidence-based strength, bones and longevity after 40."
- Funnel: reel -> comment keyword -> ManyChat DM with the free Osteoathletic 5 Test Card -> email -> Lucca's paid product.
- Keyword CTAs are prepared in platforms.json (`keyword_cta`) but stay OFF until the ManyChat flow is live and tested end to end. Otherwise people comment and get nothing.
- ManyChat TEST is live and tested (2026-12-03). Keyword CTAs only in reels built for them and outside running experiments; Instagram only (TikTok and YouTube have no keyword automation). OA-724 is posted manually on Instagram after the pilot and pinned.
- The download is never hidden behind an email: on Instagram the reel promises the card, so the DM delivers the card. The email newsletter is a separate, optional invitation.
- ManyChat: the first private reply to a comment does not create a lasting messaging opt-in; the flow needs a quick-reply button the viewer taps (that tap is the opt-in). Then deliver the PDF, then ask for the email.
- Lead magnet now: the existing Osteoathletic 5 Test Card (fits the body_tests pillar and the keyword TEST). Later: a broader "After-40 Strength & Mobility Tracker" behind START.
- Paid product only after a demand signal (repeated requests, tracker actually used, ~20 conversations or a small pre-order round). First idea: a 4-week starter kit, beta price $19-29, general fitness education, no individual medical advice.
- Platform payouts are a late bonus (thresholds valid as checked on 2026-12-02; re-check before any monetization decision): YouTube YPP ad revenue today needs 1,000 subs + 10M Shorts views in 90 days; from 1 Feb 2027 new channels need 8,000 watch hours or 20M Shorts views. TikTok Creator Rewards needs 10,000 followers + 100,000 views in 30 days, 18+, and only videos over 1 minute earn.
- Pin rule (Lucca): pin the most viral reel. Currently that is the fascia reel (1,404 reach).

## TikTok interim: TikTok Studio scheduler (2026-12-09, Lucca)
- Until vidIQ confirms in writing that its TikTok integration is audited for public posting, TikTok is scheduled by Lucca in TikTok Studio (web), packs of 10, 00:30 Berlin, AI-generated content label on, visibility everyone.
- Pack 1 (10.-19.12.): OA-512, 501, 631, 513, 502, 634, 517, 528, 505, 516 (OA-516 moved to day 10: LIFTMOR went live on TikTok 08.12.). E11 files used where tiktok_url exists. Checked 09.12. with reconcile.py: none already live on TikTok.
- Queue order is unchanged; posted.json is filled by the weekly reconcile (caption prefix match).
- vidIQ answered 09.12.: TikTok publishing is not supported in vidIQ (research only), nothing can be confirmed. vidIQ route closed. TikTok stays on TikTok Studio scheduling until Lucca decides otherwise.

## Go 2026-12-17 (current, replaces the withdrawn Go of 2026-12-09)
- Lucca gave the explicit Go on 2026-12-17: automated posting starts on 2026-12-20 at 00:30 Berlin (Instagram + YouTube via Windsor, TikTok via Buffer). The daily task trig_01KQEkeA2S1PfFcYLBj2jjwc is ENABLED; the "DISABLED until Lucca says Go" line below is historical.
- Schedule: CRON_TZ=Europe/Berlin 30 0 * * * (daily, no end date; switched 2026-12-20 after the first good run, Lucca's OK).
- Lucca's manual posts of queue reels before the Go (OA-501 on Instagram and TikTok, OA-503 on TikTok) are handled by reconcile.py (exit 2 -> next item). From 2026-12-19 Lucca posts no queue reels by hand: Windsor data can be about 2 h old, so a late manual post could be missed by the duplicate check.
- Windsor is on a 30-day trial that ends by about 2027-01-01; after it the free plan allows 1 data source (3 are needed). If Windsor calls fail with a plan or limit error: see "Windsor outage" (no halt).
- Buffer API credits showed balance 0 on 2026-12-17. If create_post is refused for credits: halt tiktok only.

## Launch 2026-12-09
- Go by Lucca 2026-12-09 12:20, withdrawn 12:32 ("noch nicht heute, ich gebe das Go"): task is DISABLED until Lucca says Go. Daily task "osteoathletic Reel täglich posten (IG + YouTube + TikTok)" trig_01KQEkeA2S1PfFcYLBj2jjwc, CRON_TZ=Europe/Berlin 30 0 * * *, enabled. First run night 09./10.12.
- Connectors on the task: Claude Code Remote, Windsor, Buffer (+ Claude Docs built-in, Stripe/Cal.com listed but not authenticated). Buffer limited by prompt to the TikTok channel and create/read tools.
- Instagram + YouTube via Windsor. TikTok via Buffer (Lucca's decision; vidIQ has no TikTok publishing). AI-generated flag mandatory; no flag support -> halt tiktok.
- First automated TikTok post is the pilot: Lucca confirms public, AI label, account; then set verified_by_lucca true in posted.json.
- Final reconciliation 2026-12-09 12:22 (dry run, fresh Instagram/TikTok/YouTube data, first 10 queue items): nothing already live on Instagram or TikTok; OA-512 already on YouTube (pilot) -> YouTube starts with the next item. TOPIC REPEAT lines (OA-512, 501, 516, 505) kept per Lucca. Duplicate groups are Lucca's own manual double posts.
- TikTok pack 1 (TikTok Studio) is obsolete once the Buffer pilot passes. Do not schedule it in parallel.
- Weekly check: trig_0175jDYrfS1N64S2o4A8DovX (Mon 10:13).

## Windsor outage (2026-12-29, Lucca: posting must keep running by itself)
Applies when Windsor refuses a call with a clear plan, trial, data-source, quota, limit or sign-in error, on a read or on the publish call itself. Such a refusal means nothing was published.
- Never halt a platform for it. If a "publishing" entry was already written for the refused publish, remove it again (commit + push). A timeout or an unclear answer is NOT a refusal: that stays "uncertain" + halt.
- Duplicate check without Windsor: use posted.json plus Buffer list_posts (status sent and error, last 30 days) of the platform's Buffer channel to build live.json. TikTok goes on this way.
- Instagram and YouTube: list_channels. If platforms.json <p>.buffer_fallback.channel_rule is met, publish tonight's item once through Buffer: same steps as TikTok, with <p>.buffer_fallback.create_post, posted.json "via": "buffer", buffer_post_id, url. Store media_id/post_id only if Buffer returns the platform's own id. First Buffer post on a platform: ask Lucca in the report to look at it; do not wait for the answer.
- No such channel: skip the platform tonight, no halt, no failed entry. Say in the first line of the report and in the push message: "Windsor aus: Instagram/YouTube in Buffer verbinden oder Windsor upgraden". The next night tries again by itself.
- Never use both ways for the same reel on the same platform.

## Posting gate (2026-12-15, ChatGPT final review)
- Before publishing, every run executes `python3 tools/plan_run.py --json plan.json`. It may publish only where action == "post", only the item named there, once. Skip reasons: disabled, halted, recovery, pilot_wait, pause_day, empty, blocked.
- An uncleared preflight REVIEW blocks that reel, not the queue (since 2026-12-29): plan_run passes it over, keeps its place and posts the next clean reel. Accepted findings are listed per reel in meta/review_ok.json (only after reading the caption).
- TikTok via Buffer: after the first automated post, TikTok waits (pilot_wait) until Lucca confirms public + AI label visible + right account and posted.json gets verified_by_lucca true.
- Tests: `python3 tests/test_plan_run.py` (no platform calls). Checklist: docs/GO_CHECKLIST_2026-12-15.md.
- First 7 days after Go: no architecture changes, no new automations/accounts/formats; fix, document, measure. Day 7: reliability only, no winner formats.
