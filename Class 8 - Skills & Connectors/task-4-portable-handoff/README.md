# Task 4 — Make It Portable

## Path chosen: Portable (not hand-off)
I loaded my `client-status-update` Skill (built in Task 1, on Claude.ai) into
a **second surface — OpenCode** (a terminal-based agentic coding tool), and
ran it there with no re-explanation.

## Why this proves portability
Skills (SKILL.md) are an open standard — they're not locked to Claude.ai.
OpenCode reads the exact same `SKILL.md` format as Claude Code. Loading my
skill there and getting the same behavior proves it's a real, reusable asset,
not something tied to one chat or one product.

## Steps taken
1. Placed the same `SKILL.md` file (unchanged from Task 1) at:
   ```
   .opencode/skills/client-status-update/SKILL.md
   ```
2. Made sure the folder was inside a git repository (OpenCode discovers
   project-local skills by walking up to the git worktree root) and restarted
   the OpenCode session so it would re-scan for skills.
3. Asked OpenCode: *"What skills do you have?"* — confirmed
   `client-status-update` was listed alongside OpenCode's built-in
   `customize-opencode` skill.
4. Pasted the same raw HSY notes used in Task 1, **without naming the skill**:
   > "ok so for HSY this week - finished the multi tenant migration,
   > tenant_id table stuff, session key encoding done, updated the n8n
   > workflows. still stuck on the meta business verification, they havent
   > approved yet, waiting on that to launch the new number. next week want
   > to start onboarding the 2nd brand once verification comes thru, maybe
   > 3-4 days work"
5. OpenCode's own reasoning trace showed `→ Skill "client-status-update"` —
   confirming it auto-triggered, exactly like in Claude.ai.

## Result
OpenCode produced the identical 4-section formatted output (Update for HSY →
✅ Completed → 🚧 In Progress/Blockers → 📅 Next Steps), jargon translated the
same way, and even auto-saved the file to `outputs/hsy-update-2026-07-19.md`
per the Skill's instructions — matching the Claude.ai result from Task 1/3
exactly.

## Troubleshooting encountered (worth documenting)
- First attempt: OpenCode only listed its own built-in `customize-opencode`
  skill — my skill wasn't detected yet.
- Cause: skills are scanned at session start, and project-local skill
  discovery requires the folder to sit inside a git worktree.
- Fix: confirmed `.opencode/skills/client-status-update/SKILL.md` path and
  content were correct, ensured the directory was a git repo, then fully
  restarted the OpenCode session (not just a new message) — after that the
  skill was detected and fired correctly.

## Screenshots
See `screenshots/` — includes:
- OpenCode listing `client-status-update` as an available skill
- The trigger showing `→ Skill "client-status-update"` in the reasoning trace
- The final formatted output matching the Claude.ai result
