# Skills & Connectors — Lecture 8 Assignment

**Name:** Muhammad Umar Ehtisham Mian
**Course:** The AI Agent Factory (Panaversity) — Skills & Connectors crash course

## Summary

This repository contains all five hands-on projects from the Skills &
Connectors assignment: building a real daily-use Skill, connecting an app
read-only, wiring the Skill and Connector together into one workflow, proving
the Skill is portable across tools, and auditing a Skill from the official
directory before trusting it.

I built a genuinely useful Skill rather than the fallback example — a
**client-status-update** Skill — since I'm client-facing on a real project
(the HSY WhatsApp concierge bot at Bigello) and write status updates for
clients regularly. This made every task in the assignment something I'll
actually keep using afterward.

## AI Tools & Apps Used

- **Claude.ai** (web) — used for building the Skill via `skill-creator`,
  connecting Google Drive, and running the combined Skill + Connector
  workflow.
- **Google Drive** — connected as the read-only Connector, holding the real
  weekly notes file used in Tasks 2 and 3.
- **OpenCode** (terminal-based agentic coding tool) — used to prove the Skill
  is portable, loading the exact same `SKILL.md` outside of Claude.ai.
- **internal-comms** — an official Anthropic/partner Skill installed from the
  Claude.ai Skills directory, audited for safety in Task 5.

## Repository Structure

| Folder | What it contains |
|---|---|
| `task-1-my-skill/` | The `client-status-update` SKILL.md, README explaining the task it solves, and the prompts used to build it |
| `task-2-connect-app/` | README on the Google Drive connector, the permission granted, and the retrieved result |
| `task-3-skill-plus-connector/` | README on the combined Skill + Connector workflow, the sentence used, and the formatted live output |
| `task-4-portable-handoff/` | README proving the Skill runs correctly on a second surface (OpenCode) |
| `task-5-skill-audit/` | Written safety assessment of the `internal-comms` Skill installed from the official directory |

Each folder contains its own README with the prompts used, how it was tested,
and (where applicable) screenshots of the working result. Private/client
details are fictional or blurred where relevant.

## What I learned

The clearest takeaway from this assignment was the split between *how* (a
Skill) and *access* (a Connector) — and how little either does alone compared
to combining them. Writing the `client-status-update` Skill once and then
watching it fire identically in both Claude.ai and OpenCode, purely because
`SKILL.md` is an open standard, made the "teach once, run anywhere" idea
concrete rather than theoretical. The audit task was also a useful reminder
that even official, trusted Skills are worth reading in plain English before
relying on them — in this case it surfaced a subtle behavioral note (proactive
connector use) that wasn't obvious from the Skill's name alone.
