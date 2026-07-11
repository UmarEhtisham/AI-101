# Trip Dues Reconciliation

Reconciles a hand-counted expected total (Rs. 4,000, 8 people x Rs. 500) against a messy JazzCash payment record with ambiguous memos.

## Rules applied
- Ali's Rs. 1,000 covers Ali AND his brother Omar.
- Usman's Rs. 300 "pizza" is not dues — ignored.
- "0300-unknown" Rs. 500 — no matching name, flagged, not assumed.
- A matching total does NOT confirm identity — unmatched payments and unpaid people reported separately.

## Findings

| Status | Person(s) | Detail |
|---|---|---|
| Covered | Ali, Omar, Sara, Bilal, Hina, Zoya, Ayesha | Rs. 3,500 matched dues |
| Still owes | Usman | Rs. 500 outstanding |
| Ignored (not dues) | Usman | Rs. 300 pizza repayment |
| Unmatched / flagged | "0300-unknown" | Rs. 500, sender unidentifiable |

Unmatched total (500) equals the amount owed (500) — coincidence, not proof. Don't assume "0300-unknown" is Usman without confirming his number.

## Action
Ask Usman if "0300-unknown" is his number. If yes → dues settled at Rs. 4,000. If no → Usman still owes Rs. 500, and the unknown payment remains a separate open item.

## Files
- `reconcile.py` — reconciliation script
- `trip_dues_reconciliation_report.pdf` — full project report
