# Prompts Used — Task 1

## 1. Initial skill-creation prompt (to skill-creator)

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

## 2. Refinement after first draft

Added after reviewing the first generated SKILL.md — made jargon translation
concrete with real examples from my stack, and added the auto-save-to-file
requirement:

```
Add specific jargon-to-plain-language examples for my exact stack: n8n workflow,
API integration, deployed to EC2 / pushed to prod, session key bugs. Also: every
time you produce an update, save it as a markdown file in the outputs folder in
addition to showing it in chat — don't ask, just do both.
```

## 3. Trigger test prompt (new chat, no skill name mentioned)

```
ok so for HSY this week - finished the multi tenant migration, tenant_id table
stuff, session key encoding done, updated the n8n workflows. still stuck on the
meta business verification, they havent approved yet, waiting on that to launch
the new number. next week want to start onboarding the 2nd brand once
verification comes thru, maybe 3-4 days work
```

Result: Skill fired automatically, produced the 4-section formatted update
(see README.md example / screenshots).

## 4. Description pressure-test

```
When would you use the client-status-update skill, and when would you NOT
use it?
```

Used to confirm the trigger scope was neither too broad nor too narrow before
finalizing.
