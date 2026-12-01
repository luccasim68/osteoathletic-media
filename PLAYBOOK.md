# osteoathletic posting playbook

Living rules for the reel pipeline. Facts, hypotheses and recommendations are labelled.

## Files
| Path | What it is |
|---|---|
| `v/OA-NNN.mp4` | Final reels, served by GitHub Pages at `https://luccasim68.github.io/osteoathletic-media/v/OA-NNN.mp4` |
| `queue.json` | Posting order. Post `items[0]` next, then remove it from the queue |
| `posted.json` | Every Instagram post (media_id, time, line 1, OA id). Source of truth for dedupe |
| `analytics/*.csv` | Raw per-reel exports from Windsor (never typed by hand) |
| `tools/validate_queue.py` | Hard checks before posting. Runs in CI on every push |
| `tools/hook_lint.py` | Rule-based warnings on caption line 1 |
| `tools/analyze.py` | Per-reel score 0-100 from an analytics CSV |
| `engine/` | Code backup of the render engine (specs, build, render, templates). No media, no secrets |

## Posting run (one reel)
1. `python3 tools/validate_queue.py` must exit 0. If not: stop, report, post nothing.
2. Take `items[0]`. Skip it if its id or caption line 1 is already in `posted.json`.
3. HEAD the URL; must be 200.
4. Publish via Windsor `create_video_post` (public, Instagram 17841427056662315).
5. On success: append `{id, media_id, posted_utc, first_line}` to `posted.json`, drop the item from `queue.json`, commit.
6. On failure: retry once after 10 minutes. Never retry a call that may have created a post: check the account's latest media first. Second failure: notify Lucca, stop.

## Caption rules (hard, enforced by validator)
- Max 5 hashtags, no repeats, only "-" (no long dashes), max 2200 chars, unique line 1.

## Hook rubric (score each 0-2 before voice generation; ship at 10+/14)
| Criterion | 2 points when |
|---|---|
| Attention | First frame is moving and shows the claim as text in under 1 s |
| Curiosity | Opens a gap the reel closes later (no answer in line 1) |
| Clarity | One idea, under 12 spoken words, no jargon |
| Emotional relevance | Touches a fear or wish 40+ viewers have (pain, falls, independence) |
| Audience relevance | Names the viewer or their situation (after 40, your back, stairs) |
| Credibility | A concrete number or body part, no hype words |
| Retention | Promise needs the whole reel to pay off; key number at beat 3+ |

## Performance loop (weekly, Monday)
1. Cadence: 1 reel per day at 00:30 Berlin (decided 2026-12-01). Review every Monday.
1. Export the last 14 days of per-reel metrics from Windsor to `analytics/ig_posts_YYYY-MM-DD.csv`.
2. `python3 tools/analyze.py analytics/<file>.csv`
3. Tag the top and bottom reel with series, story shape, voice and hook type. Write one rule.
4. Only change a production rule after the same pattern shows in at least 3 reels.

Primary metric: 3-second hold (1 - skip rate). Secondary: saves + shares per reach. Reach follows from both.
