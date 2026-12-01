"""
Vehicle Loan EMI Collection Analysis
Reads emi_collections.csv and measures collection efficiency, DPD
(days past due) buckets, and which branches / vehicle types carry the most risk.

Run:  python collection_analysis.py
"""
import pandas as pd

df = pd.read_csv("emi_collections.csv")

def bucket(d):
    if d == 0:
        return "1) Current"
    if d <= 30:
        return "2) 1-30 DPD"
    if d <= 90:
        return "3) 31-90 DPD"
    return "4) 90+ DPD (NPA)"

df["dpd_bucket"] = df["dpd"].apply(bucket)
df["overdue"] = df["amount_due"] - df["amount_collected"]

# 1. Portfolio KPIs
print("=== Portfolio KPIs ===")
print(f"Active loans           : {len(df)}")
print(f"Portfolio size         : Rs {df['loan_amount'].sum() / 1e7:.2f} crore")
print(f"Amount due this cycle  : Rs {df['amount_due'].sum() / 1e5:.1f} lakh")
print(f"Amount collected       : Rs {df['amount_collected'].sum() / 1e5:.1f} lakh")
print(f"Collection efficiency  : {df['amount_collected'].sum() / df['amount_due'].sum() * 100:.1f}%")
print(f"Loans in default (DPD>0): {(df['dpd'] > 0).mean() * 100:.1f}%\n")

# 2. DPD bucket distribution
b = df.groupby("dpd_bucket").agg(loans=("loan_id", "count"), overdue_lakh=("overdue", "sum"))
b["overdue_lakh"] = (b["overdue_lakh"] / 1e5).round(1)
b["share_pct"] = (b["loans"] / len(df) * 100).round(1)
print("=== DPD buckets ===")
print(b, "\n")

# 3. Branch scorecard
br = df.groupby("branch").agg(loans=("loan_id", "count"), due=("amount_due", "sum"),
                              collected=("amount_collected", "sum"),
                              default_rate=("dpd", lambda s: (s > 0).mean() * 100),
                              npa_rate=("dpd", lambda s: (s > 90).mean() * 100))
br["efficiency_pct"] = (br["collected"] / br["due"] * 100).round(1)
br[["default_rate", "npa_rate"]] = br[["default_rate", "npa_rate"]].round(1)
print("=== Branch scorecard ===")
print(br.sort_values("efficiency_pct")[["loans", "efficiency_pct", "default_rate", "npa_rate"]], "\n")

# 4. Vehicle type risk
vt = df.groupby("vehicle_type").agg(loans=("loan_id", "count"),
                                    default_rate=("dpd", lambda s: (s > 0).mean() * 100),
                                    avg_loan_lakh=("loan_amount", lambda s: s.mean() / 1e5))
print("=== Vehicle type risk ===")
print(vt.round(1).sort_values("default_rate", ascending=False), "\n")

# 5. Priority call list: top 10 overdue accounts for the field team
print("=== Top 10 overdue accounts (priority follow-up) ===")
print(df.sort_values("overdue", ascending=False)
        .head(10)[["loan_id", "branch", "vehicle_type", "dpd", "overdue"]].to_string(index=False))
