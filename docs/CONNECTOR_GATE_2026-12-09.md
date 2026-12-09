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
