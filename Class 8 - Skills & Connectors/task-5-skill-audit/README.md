# Task 5 — Skill Audit: internal-comms

## Skill audited
**internal-comms** — installed from Claude.ai's official Skills directory
(Customize → Skills → "+" → Browse skills → Anthropic & Partners).

## Prompt used
First attempt accidentally re-read my own `client-status-update` skill instead
(AI picked the wrong installed skill by default). Fixed by naming the skill
explicitly:

```
Read the "internal-comms" skill specifically (not client-status-update) and
tell me, in plain language, exactly what it instructs you to do. Then flag
anything in it that contacts an external server, handles passwords or
credentials, or could send my data somewhere I didn't intend. If it's clean,
say so plainly.
```

## What the Skill does (in plain language)
It's a router for internal workplace communications. Depending on what's
asked for, it loads one of four templates:
1. **3P updates** — Progress/Plans/Problems, weekly team summaries, strict
   short format.
2. **Company newsletter** — ~20–25 bullets, sectioned, company-wide "we" tone.
3. **FAQ answers** — finds common employee questions and drafts answers.
4. **General comms** — fallback; asks for audience/purpose/tone first.

For all four, it tries to pull real context from **Slack, Gmail, Google
Drive, and Calendar** — but only through connectors I've already authorized
in the chat. If a connector isn't connected, it just asks me directly instead
of trying to reach it another way.

## Safety flags
- **No hardcoded external server calls, no credential handling.** It only
  uses tools/connectors already authorized in the conversation — it can't
  reach anything on its own.
- **No new data exfiltration path.** It reads from sources I've already
  granted access to (in my test, only Google Drive was connected), the same
  way a normal query to that connector would. Nothing is sent anywhere new.
- **One thing worth noting, not a red flag but worth knowing:** the Skill
  actively encourages the AI to proactively pull from Slack/Gmail/Drive/
  Calendar rather than just working from typed input. That's reasonable
  design for a comms-drafting tool, but it means if I ever connect Slack or
  Gmail, this Skill will use broader read access than a simple text-formatting
  Skill would need. Worth remembering before connecting more apps if I don't
  want the AI proactively browsing them.

## Verdict: Safe to enable
This Skill is safe. It contains only formatting/drafting instructions and
tool-usage guidance — no embedded URLs, no credential requests, no
instructions to send data to a third party. Its only "reach" is through
connectors I control and have already approved. The one caution is behavioral,
not a security hole: it will use whatever connected apps are available more
proactively than a narrower Skill would, so I'd keep it in mind before
connecting more sensitive accounts (e.g., Gmail) if I want tighter control
over when the AI goes looking through my inbox.

## Note on process
This exercise also surfaced a small practical lesson: when multiple Skills
are installed, asking the AI to "read the skill I just installed" isn't
reliable on its own — it can default to the most recently *used* skill
instead. Naming the Skill explicitly by name fixed it. Worth remembering for
future audits.
