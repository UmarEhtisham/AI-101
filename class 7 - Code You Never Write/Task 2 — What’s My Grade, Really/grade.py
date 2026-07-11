quizzes = [73, 66, 86, 42, 81, 75, 62, 55, 61, 77]
assignments = [72, 73, 50, 95, 74, 77, 89, 98]
midterm = 78

# Drop lowest 2 quizzes
sorted_q = sorted(quizzes)
dropped_q = sorted_q[:2]
kept_q = sorted_q[2:]
quiz_avg = sum(kept_q) / len(kept_q)

# Drop lowest 1 assignment
sorted_a = sorted(assignments)
dropped_a = sorted_a[:1]
kept_a = sorted_a[1:]
assignment_avg = sum(kept_a) / len(kept_a)

print("Dropped quizzes:", dropped_q)
print("Kept quizzes:", kept_q, "-> avg:", round(quiz_avg,4))
print("Dropped assignment:", dropped_a)
print("Kept assignments:", kept_a, "-> avg:", round(assignment_avg,4))

quiz_contrib = quiz_avg * 0.15
assignment_contrib = assignment_avg * 0.15
midterm_contrib = midterm * 0.30

print("\nWeighted contributions so far:")
print("Quiz contribution (15%):", round(quiz_contrib,4))
print("Assignment contribution (15%):", round(assignment_contrib,4))
print("Midterm contribution (30%):", round(midterm_contrib,4))

raw_sum = quiz_contrib + assignment_contrib + midterm_contrib
completed_weight = 0.15+0.15+0.30
scaled_current = raw_sum / completed_weight

print("\nRaw weighted sum (out of 60% completed):", round(raw_sum,4))
print("Current grade scaled to 100% (based on completed weight only):", round(scaled_current,4))

target = 80.0

# Case A: Final <= Midterm -> normal weights
final_A = (target - quiz_contrib - assignment_contrib - midterm_contrib) / 0.40

# Case B: Final > Midterm -> final replaces midterm's 30% weight, still counted at 40% too
final_B = (target - quiz_contrib - assignment_contrib) / 0.70

print("\nCase A (Final <= Midterm) required final:", round(final_A,4), "-> valid?", final_A <= midterm)
print("Case B (Final > Midterm) required final:", round(final_B,4), "-> valid?", final_B > midterm)
