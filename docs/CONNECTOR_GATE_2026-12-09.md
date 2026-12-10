# Connector gate - evidence 2026-12-09 11:40 Berlin

Source: list_triggers (read-only) + Lucca's account Connectors screenshot (11:37).

## Lucca's change (account level)
- Canva, Goodnotes, Spotify, Supabase, Wix: tools no longer offered (tool badge gone; tools vanished from the live session).
- Still offering tools: Buffer 24, Gmail 30, Google Calendar 9, Google Drive 15, Higgsfield 225, Netlify 16, vidIQ 117, Viexmax Clipping 121, Windsor 24.
- Lucca reports the non-essential ones set to "Needs approval". Not verifiable from the API.

## Task configuration (unchanged by the account change)
| Task | Attached connectors | tool_policy_overrides | permission_mode |
|---|---|---|---|
| v2 trig_01SsjuAPqHmaAHnDaE6TaXqb (disabled) | 18 incl. Gmail, Drive, Buffer, vidIQ, Supabase, Stripe | none | auto |
| Weekly trig_01N198qc4BRtXiYtAdxVVYvb (enabled) | 16 | none | auto |
| v1 trig_01FyBvfCkt5d5Scgg7jDGpCs (disabled) | 16 | none | auto |

## Finding
- permission_mode "auto" = runs go ahead without waiting for approval. "Needs approval" on a connector therefore does NOT block a nightly run while the task itself auto-approves.
- update_trigger cannot detach connectors or change permission_mode.

## Gate status: OPEN (not passed)
Required: Lucca turns off "Automatically approve" in the v2 task settings (and the weekly task). Windsor stays "Always allow", so posting still runs; Gmail/Drive/Buffer/vidIQ etc. then need an approval nobody gives at night.
Re-verify with list_triggers: permission_mode must no longer be "auto".

## Update 12:11 Berlin - gate PASSED (connector part)
Per-task connector list in the app is display-only, so the tasks were recreated after Lucca removed connectors at account level (Lucca's request).
| Task | ID | State | Connectors (list_triggers) |
|---|---|---|---|
| v3 posting IG+YT | trig_01Xqa8LYcQvXTXrkZkcPvstH | disabled, placeholder run_once 2027-03-01 | Windsor, Claude Code Remote, Claude Docs (built-in), Stripe + Cal.com (listed, not authenticated) |
| Weekly v2 | trig_0175jDYrfS1N64S2o4A8DovX | enabled, Mon 10:13 Berlin | same 5 |
| Weekly (old) | trig_01N198qc4BRtXiYtAdxVVYvb | disabled 12:10, Lucca deletes | 16 |
| v2 posting (old) | trig_01SsjuAPqHmaAHnDaE6TaXqb | disabled, Lucca deletes | 18 |
| v1 posting (old) | trig_01FyBvfCkt5d5Scgg7jDGpCs | disabled, Lucca deletes | 16 |
No Gmail, Drive, Calendar, Buffer, vidIQ, Higgsfield, Netlify, Viexmax, Supabase, Wix, Canva, Spotify, Goodnotes on the new tasks.
Note: if Lucca reconnects any of those at account level, new tasks would inherit them again; existing tasks keep their stored list.
On Go: use v3 (set cron CRON_TZ=Europe/Berlin 30 0 * * *, enable). permission_mode stays auto (Lucca's choice).

## Update 2026-12-10 11:57 Berlin - Buffer hardened
- Lucca re-authenticated Buffer and set Delete Post + Edit Post to Blocked: both tools are no longer offered in the session (verified).
- TikTok channel 6b193b4d5ead0a865d6bc9f3 (@osteoathletic): connected, not locked, defaultToReminders false (get_channel).
