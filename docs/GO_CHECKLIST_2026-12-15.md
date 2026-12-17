# Go checklist (ChatGPT final review 2026-12-15)

Decisions taken over: 77 REVIEW hints are cleared position by position before posting (enforced by tools/plan_run.py: an uncleared REVIEW blocks the reel; accepted ones go to meta/review_ok.json); OA-516 stays at pos 4 as TOPIC REPEAT; TikTok pilot runs live, one post only until Lucca verifies it; customer-mail task must be recreated with Gmail only; no architecture changes in the first 7 days; no winner formats on day 7.

| # | Check | Owner | Status 2026-12-15 |
|---|---|---|---|
| 1 | Customer-mail task has Gmail only | Lucca (switch Windsor + Buffer off), Claude (recreate, list_triggers) | PASS 2026-12-16 00:08: recreated as trig_01TLoc2ER7TaX73Hjx4cebPa with Gmail + Claude Code Remote + Claude Docs + Stripe/Cal.com (unauthenticated); no Windsor, no Buffer. Old task deleted. |
| 2 | Posting task has only Windsor, Buffer, Claude Code Remote (+ Claude Docs, Stripe/Cal.com unauthenticated) | Claude | PASS (list_triggers 15.12.) |
| 3 | Kill switch per platform tested | Claude | PASS: tests/test_plan_run.py, 17/17 (halt per platform, others continue, partial failure, uncertain, pilot wait, REVIEW block, disabled) |
| 4 | First 14 positions clean preflight | Claude | PASS (0 BLOCKER, 0 REVIEW after OA-631 false positive cleared) |
| 5 | OA-516 documented as TOPIC REPEAT | Claude | PASS (reconcile 09.12., weekly 14.12.) |
| 6 | Manual posts reconciled with queue | Claude | at Go (fresh Windsor pull) |
| 7 | TikTok channel id + AI label re-checked | Claude | PASS 10.12. (6b193b4d..., defaultToReminders false); recheck at Go |
| 8 | reconcile right before start | Claude | at Go |
| 9 | No accidental duplicates in first group | Claude | at Go + first 7 reports |
| 10 | Lucca's Instagram drafts done | Lucca | OPEN |
| 11 | Instagram reinstalled, account checked | Lucca | OPEN |
| 12 | Lucca's final live check | Lucca | OPEN |
| 13 | Explicit Go | Lucca | PASS 2026-12-17: Go for 2026-12-20 00:30 Berlin; task enabled (cron 20-31 Dec as start guard) |

Technical enforcement added 2026-12-15: tools/plan_run.py is the only source of "what may be posted tonight". The run publishes only where action == post, for exactly that item. Platforms are independent (status per platform in posted.json); a halted, uncertain or failed platform never makes another platform re-post.
Limits that stay prompt-only: Windsor has no per-tool block for edit/delete; channel/account ids are pinned in platforms.json and checked after posting.

## Re-check 2026-12-16 ~12:00 Berlin (after Lucca reconnected Windsor + Buffer)
- Windsor get_connectors: instagram 17841427056662315 (osteoathletic), tiktok_organic Osteoathletic, youtube 145937. OK.
- Buffer get_channel 6b193b4d5ead0a865d6bc9f3: tiktok, not disconnected/locked, defaultToReminders false. delete_post/edit_post not offered (blocked). OK.
- Buffer response now carries "credits": {"balance": 0} with a buy link (API credits). Unknown whether create_post needs credits; if it fails, the run halts TikTok only. Watch in the first run.
- list_triggers: posting task (disabled) Windsor + Buffer + Claude Code Remote (+ Docs, Stripe/Cal.com unauthenticated); weekly check Windsor + Claude Code Remote; customer mail Gmail only. #2 and #7 PASS.

## Pre-start check 2026-12-17 (Claude, read-only)
- validate_queue: 220 items, 0 errors. preflight: 0 BLOCKER, 77 REVIEW (handled by plan_run + review_ok). tests/test_plan_run.py: ALL PASS.
- Video URLs of queue pos 1-21 (and their tiktok_url files): HTTP 200.
- Fresh Windsor pull + reconcile (dry run): OA-501 already live on Instagram and TikTok (manual), OA-503 live on TikTok (manual); exit 2 handled. Night 1 plan: Instagram OA-512, YouTube OA-501, TikTok OA-512.
- 7-night simulation in a copy: the gate never picks an item twice per platform.
- Buffer: channel 6b193b4d... connected, no scheduled/draft/error posts; API credits 0.
- Open on Lucca's side: #10 Instagram drafts, #11 Instagram account check, #12 final live check; TikTok Studio must have no scheduled reels.
