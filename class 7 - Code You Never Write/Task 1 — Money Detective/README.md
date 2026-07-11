# Money Detective — Statement Analysis (Jan–Mar 2026)

## Files
- `analyze_statement.py` — single script, run as `python analyze_statement.py <file.xlsx>`
- `money_detective_project_report.pdf` — full project report

## Balance Verification
- Opening: 200,000 → Closing: 330,509 (matches sheet, 0 mismatches row-by-row)
- Income: 255,000 | Spending: -124,491 (both match sheet totals)

## Recurring Charges

| Merchant | Frequency | Amount |
|---|---|---|
| Careem Ride | ~every 3 days | 251–349 |
| Coffee Shop | ~weekly | 383–453 |
| Foodpanda Order | ~every 5 days | 630–854 |
| Grocery Store - Al Fatah | ~every 4 days | 2,228–3,181 |
| Gym Membership Fee | monthly | 3,000 (fixed) |
| LESCO Electricity Bill | monthly (variable) | 4,179–4,429 |
| Mobile Load Self | monthly | 500 (fixed) |
| Netflix Subscription | monthly | 1,100 (fixed) |
| Restaurant Dinner | monthly | 2,695–3,067 |
| Spotify Premium | monthly | 410 (fixed) |

*Merchant normalization: "Electricity Bill LESCO" and "LESCO Bill Payment" treated as the same merchant (LESCO Electricity Bill).*

## Possible Forgotten Subscriptions
- **Spotify Premium** — 410/month, fixed
- **Netflix** — 1,100/month, fixed
- ~~Mobile Load Self~~ — flagged by the heuristic but it's a self-initiated top-up, not a subscription (false positive)

## Duplicate Payment Found
- **Jan 5 & Jan 6, 2026** — LESCO Electricity Bill, -4,179 both times, 1 day apart. Same merchant (after normalization), same amount, within 5 days → real duplicate. This is the concrete, recoverable leak.
- No other duplicates found across all 101 transactions.

## Monthly Breakdown

| Month | Spending | Income |
|---|---|---|
| Jan 2026 | -43,872 | 85,000 |
| Feb 2026 | -39,678 | 85,000 |
| Mar 2026 | -40,941 | 85,000 |

## Bottom Line
Statement is internally consistent (balance checks out). Main actionable finding: the duplicate LESCO payment (~4,179) — worth confirming with the utility/bank. Netflix + Spotify (1,510/month combined) are candidates to review if forgotten.
