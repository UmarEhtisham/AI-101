# Task 3 — Wire Skill + Connector Together

## The combined workflow
This task chains Task 1 (the `client-status-update` Skill) and Task 2 (the
Google Drive connector) into one plain-English request. The Connector fetches
the live file from Drive; the Skill formats it into a client-ready update —
no manual copy-paste, no re-explaining the format.

## Sentence used
```
Pull this week's HSY notes from my Drive and make a client status update.
```

## What happened
1. The Drive connector searched my Drive, found `HSY_Weekly_Notes.md` (the
   same file connected/read in Task 2), and read its raw content.
2. The `client-status-update` Skill (from Task 1) fired automatically on the
   phrase "client status update" — no need to name the skill.
3. The Skill converted the raw notes into the standard 4-part format:
   Summary → Completed → Blockers → Next Steps, stripping jargon
   (e.g. "n8n workflows" → not mentioned by tool name, "EC2/Traefik deploy" →
   "live server updates") and phrasing the Meta verification blocker
   diplomatically since it isn't the client's fault.
4. Result was saved as `hsy-update-2026-07-19.md` in this folder.

## Result (formatted, from live Drive data)
See `hsy-update-2026-07-19.md` in this folder for the full formatted output.

## Spot-check against the source
Compared the formatted update against the raw `HSY_Weekly_Notes.md` file:
- Multi-tenant migration, session key work, Chatwoot bug fix, and EC2 deploy
  → all correctly reflected under Completed.
- Meta verification → correctly the only Blocker, phrased without blaming
  anyone.
- Second-brand onboarding (3–4 days) and the admin panel dark-mode item →
  both correctly carried into Next Steps.
No facts were invented or dropped; jargon was translated as instructed by the
Skill.

## Screenshots
See `screenshots/` — chat showing the single sentence request, the Drive
file being fetched, and the final formatted output (safe/fake data, no
blurring needed).
