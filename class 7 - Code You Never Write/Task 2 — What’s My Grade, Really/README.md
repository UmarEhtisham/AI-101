# Grade Calculator — Findings

**Problem:** compute current course grade with drop rules + a conditional rule where the final exam score can replace the midterm's weight if it's higher.

**Tool used:** Claude (Sonnet 5), code execution.

**Dropped scores**
- Quizzes: dropped 42, 55 (lowest 2 of 10)
- Assignments: dropped 50 (lowest 1 of 8)

**Averages & contributions**
| Category | Avg | Weight | Contribution |
|---|---|---|---|
| Quiz | 72.625 | 15% | 10.89 |
| Assignment | 82.571 | 15% | 12.39 |
| Midterm | 78 | 30% | 23.40 |

**Current grade (scaled to completed 60% weight):** 77.80%

**Final score needed for 80% overall:** 81.03 (round up to 82)

**Why not a simpler answer:** the rule "if Final > Midterm, Final takes the 30% weight too" is self-referential — the final score decides which formula applies to itself. Solving the plain 40%-weight case gives 83.30, but that's *greater* than the midterm (78), which contradicts that formula's own assumption, so it's invalid. Solving the replacement case (Final effectively weighted 70%) gives 81.03, which *is* greater than 78 — consistent with itself. That's the correct answer.

**Files:**
- `grade_calculator_report.md` — full report (prompt, verification, findings)
- `grade_calculator_report.html` — same report, HTML format
- `grade.py` — calculation script
