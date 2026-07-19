# Task 1 — Client Status Update Skill

## What it does
I'm an Agentic AI Engineer at Bigello, currently client-facing on the HSY WhatsApp
concierge project. Every week I write status updates for the client — same
structure every time (what's done, what's blocked, what's next), but I was
retyping the format and manually stripping out technical jargon each time.

This Skill takes my raw, messy work notes (however I happen to type them —
half-sentences, no punctuation, mixed tech terms) and turns them into a clean,
professional, non-technical update ready to send to a client. It:

- Translates engineering jargon into plain outcomes (e.g. "n8n workflow" → "automation")
- Always follows the same 4-part structure: Summary → Completed → Blockers → Next Steps
- Phrases client-caused blockers diplomatically instead of bluntly
- Keeps the update under 200 words
- Saves the result as a markdown file automatically, in addition to showing it in chat

## Why I chose this
This is a task I do every single week for at least one client (HSY), and will
keep doing for every future Bigello/Vebotics client engagement. It's a real,
recurring piece of friction — not a one-off — which is exactly the kind of task
the course says is worth turning into a Skill. It saves me 10–15 minutes per
update and keeps my tone consistent no matter how rushed or messy my notes are.

## AI tool used
Claude.ai (web), using the built-in `skill-creator` skill to build this.

## Prompt used (initial)

```
Use the skill-creator skill to build me a client-status-update skill.

Whenever I ask for a "client update" or "status update for [client name]",
take my raw, messy notes about what I did (bug fixes, features shipped,
blockers, next steps) and format them as:

1. A one-line summary (what changed since last update)
2. ✅ Completed — bullet list, plain non-technical language
3. 🚧 In Progress / Blockers — bullet list, with what's needed to unblock
4. 📅 Next Steps — bullet list with rough timeline if I gave one

Rules:
- No jargon (don't say "n8n workflow" — say "automation")
- Keep it under 200 words
- Professional but warm tone, not robotic
- If I mention a blocker caused by the client (e.g. waiting on their asset),
  phrase it diplomatically, not blaming

Ask me anything you need, then build it.
```

skill-creator asked clarifying questions about output format and delivery, which
led to two refinements added to the final SKILL.md:
- Explicit jargon-translation examples (n8n, API, EC2, session keys) since I work
  in this exact stack daily
- A rule to always save the update as a markdown file in addition to the chat reply

## How I tested it
1. Saved the Skill (Customize → Skills → Save skill).
2. Opened a brand-new chat (no mention of the skill by name).
3. Pasted raw HSY notes directly: *"ok so for HSY this week - finished the multi
   tenant migration... still stuck on the meta business verification..."*
4. Confirmed the Skill fired automatically and returned the 4-section formatted
   update, jargon-free, under 200 words, with the blocker phrased diplomatically.
5. Repeated with a different client name and messier notes to confirm consistency.

## Screenshots
See `screenshots/` in this folder — includes the skill saved in Customize → Skills,
and the auto-trigger test in a new chat with the formatted output.
