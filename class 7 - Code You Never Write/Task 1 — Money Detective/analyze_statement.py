"""
Analyze a bank statement Excel file: verify balance, find recurring charges,
flag possible forgotten subscriptions, flag duplicate payments, monthly breakdown.

Usage: python analyze_statement.py <path_to_xlsx>
"""
import sys
import numpy as np
import pandas as pd
from itertools import combinations

FILE = sys.argv[1] if len(sys.argv) > 1 else "statement_of_record_jan_mar_2026.xlsx"

# ---------- 1. Load ----------
raw = pd.read_excel(FILE, header=None)
opening_balance = float(raw.iloc[2, 1])

# transaction block starts after header row containing 'Date', ends at first blank row after it
header_row = raw[raw[0] == "Date"].index[0]
block = raw.iloc[header_row + 1:]
blank_rows = block[block[0].isna()].index
end_row = blank_rows[0] if len(blank_rows) else raw.index[-1] + 1
data = raw.loc[header_row + 1:end_row - 1].copy()
data.columns = ["Date", "Description", "Amount", "Balance"]
data["Date"] = pd.to_datetime(data["Date"])
data["Amount"] = data["Amount"].astype(float)
data["Balance"] = data["Balance"].astype(float)
data = data.reset_index(drop=True)

# sheet's own summary rows (if present)
summary = raw[raw[0].isin(["Total Income", "Total Spending", "Closing Balance"])]
sheet_income = float(summary.loc[summary[0] == "Total Income", 1].values[0]) if not summary.empty else None
sheet_spending = float(summary.loc[summary[0] == "Total Spending", 1].values[0]) if not summary.empty else None
sheet_closing = float(summary.loc[summary[0] == "Closing Balance", 1].values[0]) if not summary.empty else None

print(f"Loaded {len(data)} transaction rows. Opening balance: {opening_balance}")

# ---------- 2. Verify running balance row-by-row ----------
bal = opening_balance
mismatches = []
for i, row in data.iterrows():
    bal += row["Amount"]
    if abs(bal - row["Balance"]) > 0.01:
        mismatches.append((i, row["Date"].date(), row["Description"], row["Amount"], row["Balance"], bal))

computed_closing = opening_balance + data["Amount"].sum()
computed_income = data.loc[data["Amount"] > 0, "Amount"].sum()
computed_spending = data.loc[data["Amount"] < 0, "Amount"].sum()

print("\n--- Balance verification ---")
print(f"Row-by-row mismatches: {len(mismatches)}")
for m in mismatches:
    print("  MISMATCH:", m)
print(f"Computed closing balance: {computed_closing}"
      + (f"  | sheet: {sheet_closing}  | match: {computed_closing == sheet_closing}" if sheet_closing is not None else ""))
print(f"Computed income: {computed_income}"
      + (f"  | sheet: {sheet_income}  | match: {computed_income == sheet_income}" if sheet_income is not None else ""))
print(f"Computed spending: {computed_spending}"
      + (f"  | sheet: {sheet_spending}  | match: {computed_spending == sheet_spending}" if sheet_spending is not None else ""))

# ---------- 3. Normalize merchant names (fix spelling inconsistencies) ----------
def normalize(desc: str) -> str:
    d = desc.strip()
    if "LESCO" in d.upper():
        return "LESCO Electricity Bill"
    return d

data["Merchant"] = data["Description"].apply(normalize)

# ---------- 4. Recurring charges (same merchant, 2+ occurrences) ----------
print("\n--- Recurring charges (Merchant, Count, AvgGapDays, MinAmt, MaxAmt, FixedAmount) ---")
recurring_rows = []
for merchant, grp in data.groupby("Merchant"):
    grp = grp.sort_values("Date")
    dates = grp["Date"].tolist()
    amounts = grp["Amount"].tolist()
    if len(dates) < 2:
        continue
    gaps = [(dates[i + 1] - dates[i]).days for i in range(len(dates) - 1)]
    avg_gap = round(np.mean(gaps), 1)
    fixed = max(amounts) == min(amounts)
    recurring_rows.append([merchant, len(dates), avg_gap, min(amounts), max(amounts), fixed])
    print(f"  {merchant:<28} count={len(dates):<3} avg_gap={avg_gap:<6} min={min(amounts):<10} max={max(amounts):<10} fixed_amount={fixed}")

# ---------- 5. Possible forgotten subscriptions ----------
# heuristic: monthly-ish cadence (25-32 day avg gap), fixed amount, small spend
print("\n--- Possible forgotten subscriptions ---")
for r in recurring_rows:
    merchant, count, avg_gap, min_amt, max_amt, fixed = r
    if fixed and min_amt < 0 and 25 <= avg_gap <= 32 and abs(min_amt) <= 1500:
        print(f"  FLAG: {merchant} — {abs(min_amt)}/month, fixed, recurring {count}x")

# ---------- 6. Duplicate / repeated payments ----------
# same normalized merchant + same amount + within 5 days (spending only)
print("\n--- Duplicate / repeated payments (same merchant, same amount, within 5 days) ---")
spend = data[data["Amount"] < 0]
dup_found = False
for merchant, grp in spend.groupby("Merchant"):
    grp = grp.sort_values("Date").reset_index()
    for i, j in combinations(range(len(grp)), 2):
        r1, r2 = grp.loc[i], grp.loc[j]
        if r1["Amount"] == r2["Amount"] and abs((r2["Date"] - r1["Date"]).days) <= 5:
            dup_found = True
            print(f"  DUPLICATE: {merchant} | {r1['Date'].date()} & {r2['Date'].date()} | amount {r1['Amount']} "
                  f"(orig rows: '{r1['Description']}' / '{r2['Description']}')")
if not dup_found:
    print("  None found.")

# ---------- 7. Monthly spending breakdown ----------
print("\n--- Monthly breakdown (spending vs income) ---")
tmp = data.copy()
tmp["Month"] = tmp["Date"].dt.strftime("%Y-%m")
monthly = tmp.groupby("Month")["Amount"].agg(
    Spending=lambda s: s[s < 0].sum(),
    Income=lambda s: s[s > 0].sum()
)
print(monthly.to_string())

print(f"\nDone. Rows processed: {len(data)}. Rows skipped: {raw.shape[0] - len(data) - (header_row + 1)}")
