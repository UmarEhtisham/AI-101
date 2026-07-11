import io, csv

raw_csv = """Date,From,Amount,Memo
2025-09-02,Ali,1000,trip me + my brother Omar
2025-09-02,Sara,500,trip dues
2025-09-03,Bilal,500,
2025-09-03,Hina,500,class trip
2025-09-05,0300-unknown,500,
2025-09-05,Usman,300,pizza
2025-09-06,Zoya,500,dues
2025-09-08,Ayesha,500,trip
"""

EXPECTED_PER_PERSON = 500
PEOPLE = ["Ali","Omar","Sara","Bilal","Hina","Zoya","Ayesha","Usman"]
EXPECTED_TOTAL = 4000

rows = list(csv.DictReader(io.StringIO(raw_csv)))

covered = set()
unmatched_payments = []
ignored_payments = []
matched_dues_total = 0

for r in rows:
    name = r["From"].strip()
    amt = int(r["Amount"])
    memo = r["Memo"].strip().lower()

    # Rule: Usman's 300 pizza is not dues
    if name == "Usman" and amt == 300 and "pizza" in memo:
        ignored_payments.append((r, "not dues - repayment for pizza, per personal rule"))
        continue

    # Rule: unknown sender, do not guess
    if name == "0300-unknown":
        unmatched_payments.append((r, "sender name does not match any of the 8 people - not matched"))
        continue

    # Rule: Ali's 1000 covers Ali + Omar
    if name == "Ali" and amt == 1000:
        covered.add("Ali")
        covered.add("Omar")
        matched_dues_total += amt
        continue

    # Normal case: name matches a known person for exactly one due (500)
    if name in PEOPLE:
        covered.add(name)
        matched_dues_total += amt
    else:
        unmatched_payments.append((r, "sender name not in roster of 8 people"))

still_owe = [p for p in PEOPLE if p not in covered]

print("=== RECONCILIATION REPORT ===\n")
print(f"Expected total (8 x {EXPECTED_PER_PERSON}): {EXPECTED_TOTAL}")
print(f"Matched dues total (excluding ignored/unmatched): {matched_dues_total}\n")

print("-- COVERED (dues paid) --")
for p in sorted(covered):
    print(f"  {p}")

print("\n-- STILL OWES --")
if still_owe:
    for p in still_owe:
        print(f"  {p} (owes {EXPECTED_PER_PERSON})")
else:
    print("  none")

print("\n-- IGNORED PAYMENTS (per your rules, not counted as dues) --")
for r, reason in ignored_payments:
    print(f"  {r['Date']} | {r['From']} | {r['Amount']} | memo='{r['Memo']}' -> {reason}")

print("\n-- UNMATCHED PAYMENTS (flagged, not assumed) --")
for r, reason in unmatched_payments:
    print(f"  {r['Date']} | {r['From']} | {r['Amount']} | memo='{r['Memo']}' -> {reason}")

print("\n-- GAP CHECK --")
owed_by_unpaid = len(still_owe) * EXPECTED_PER_PERSON
unmatched_total = sum(int(r["Amount"]) for r, _ in unmatched_payments)
print(f"Amount still owed by unpaid people: {owed_by_unpaid}")
print(f"Amount sitting in unmatched payments: {unmatched_total}")
print(f"Note: unmatched total ({unmatched_total}) happens to equal owed total ({owed_by_unpaid}),")
print("but this is NOT proof the unknown sender is the unpaid person(s). Reported separately as required.")
