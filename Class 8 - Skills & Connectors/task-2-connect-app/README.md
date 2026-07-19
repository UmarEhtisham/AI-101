# Task 2 — Connect One App, Read-Only

## App connected
**Google Drive** (via Claude.ai Connectors — Customize → Connectors → Google Drive → Connect).

## What I did
1. Uploaded a real file (`HSY_Weekly_Notes.md`) containing this week's raw HSY
   project notes to my Google Drive.
2. Connected Google Drive to Claude.ai and enabled it for the chat.
3. Asked Claude: *"Find HSY_Weekly_Notes in my Drive and summarize it in 3
   sentences with the key facts."*
4. Claude searched Drive, opened the file, and returned a summary — no manual
   copy-paste of the file content into the chat.

## Result (AI summary from the connected Drive file)
This week's HSY notes cover the completed multi-tenant migration (shared
tenant_id structure, session key encoding, updated n8n workflows tested on 2
dummy tenants) plus a Chatwoot handoff bug fix and a clean EC2/Docker/Traefik
deploy. The main blocker is Meta's business verification for the new WhatsApp
number, which is holding up second-brand onboarding (~3–4 days once cleared).
A minor admin panel dark-mode UI fix is noted but not started, low priority.

## Verification
Compared the summary against the original `HSY_Weekly_Notes.md` file — all
facts (migration status, blocker, timeline, minor UI item) matched the source
with nothing invented or omitted.

## Permission granted (one sentence)
I granted Google Drive **read-only** access scoped to my own account's files
(Claude can only see what I can already see — not my whole company's Drive) —
I would only need **write** access if I later wanted Claude to save formatted
outputs (like the Task 3 client update) directly back into a Drive folder.

## Screenshots
See `screenshots/` — includes: Connectors panel showing Google Drive
connected/enabled, and the chat result pulling the real summary from the file
(private details already fake/safe, no blurring needed).
