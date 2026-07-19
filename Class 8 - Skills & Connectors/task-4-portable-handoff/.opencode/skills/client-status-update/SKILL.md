---
name: client-status-update
description: Turns Umar's raw, messy work notes (bug fixes, features shipped, blockers, next steps) into a polished client-facing status update. Use this whenever Umar asks for a "client update," "status update for [client name]," "update for [client]," or pastes messy notes and asks you to write/format them for a client. Trigger even if he doesn't use those exact words but is clearly describing work done for a named client and wants it turned into something professional to send. Do NOT use for internal engineering notes, changelogs, or updates not meant for a client.
---

# Client Status Update

Converts raw, unstructured notes into a short, professional, non-technical client update.

## When to use
Trigger on: "client update", "status update for [client]", "write an update for [client]", or messy pasted notes + "turn this into an update for the client." If Umar names a client but gives no notes, ask him to paste them.

## Output structure (always this order)
1. **One-line summary** — what changed since the last update, in plain language.
2. **✅ Completed** — bullet list, plain non-technical language.
3. **🚧 In Progress / Blockers** — bullet list, each blocker paired with what's needed to unblock it.
4. **📅 Next Steps** — bullet list, with rough timeline if Umar gave one (if he didn't give a timeline, don't invent one).

## Rules
- **No jargon.** Translate technical terms into plain outcomes:
  - "n8n workflow" → "automation"
  - "API integration" → "connecting the two systems"
  - "deployed to EC2" / "pushed to prod" → "live on the server" / "now live"
  - "fixed session key bug" → "fixed a bug that was causing [user-facing symptom]"
  - General rule: describe the *result for the client*, not the tool or implementation.
- **Under 200 words** total.
- **Tone**: professional but warm — like a competent person giving a friendly heads-up, not a robotic report. Contractions are fine. No corporate filler ("As per our previous discussion...").
- **Client-caused blockers**: phrase diplomatically. Never say "waiting on you" bluntly or imply fault.
  - Instead of "Client hasn't sent the logo files yet, blocking design" → "Once we have the final logo files, we can wrap up the design piece — happy to work from placeholders in the meantime if that's faster."
  - Frame as collaborative next action, not a complaint.
- If Umar's notes don't mention a section (e.g. no blockers), omit that section rather than padding it with "None at this time."
- Keep client name in a header line if provided: `**Update for [Client Name]**` before the summary.

## Output delivery
Provide the update as plain text directly in the chat response AND save it as a markdown file (e.g. `[client-name]-update-[date].md`) in the outputs folder so Umar can grab it as a file too. Do both every time, don't ask.

## Example

**Input (raw notes from Umar):**
"ok so for HSY this week - finished the multi tenant migration, tenant_id table stuff, session key encoding done, updated the n8n workflows. still stuck on the meta business verification, they havent approved yet, waiting on that to launch the new number. next week want to start onboarding the 2nd brand once verification comes thru, maybe 3-4 days work"

**Output:**

**Update for HSY**

Quick update on this week's progress and what's next.

**✅ Completed**
- Finished the backend upgrade that lets us run multiple brands on the same system securely
- Improved how customer sessions are handled behind the scenes for better reliability

**🚧 In Progress / Blockers**
- Waiting on Meta's business verification approval before we can launch the new WhatsApp number — this is in their hands now, and we'll move the moment it clears

**📅 Next Steps**
- Once verification is approved, we'll begin onboarding the second brand (estimated 3–4 days of work)

---

## Notes for Claude
- If notes are a stream-of-consciousness paragraph, extract the discrete items yourself — don't just re-punctuate the paragraph.
- If unsure whether something is "completed" vs "in progress," default to how Umar phrased it (past tense = completed).
- Don't editorialize with extra praise or business fluff — clarity and warmth, not salesmanship.
