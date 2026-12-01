# Vehicle Loan EMI Collection Analysis (Python)

An analysis of 300 commercial vehicle loans (trucks, pickups, tractors, cars) across 5 branches in Madhya Pradesh. The goal is to measure collection efficiency, track overdue loans by DPD (days past due) bucket, and give the collections team a clear list of where to focus.

**Tools:** Python · pandas · DPD bucketing · Branch scorecards · Risk segmentation

> This project reflects the kind of work I did as a Business Analyst at a vehicle finance company. The dataset is a sample dataset I created; it contains no real borrower data.

---

## Dataset

`emi_collections.csv`: 300 rows, one row per loan

| Column | Description |
|---|---|
| loan_id | Loan account number |
| branch | Bhopal, Chhindwara, Sagar, Hoshangabad, Betul |
| vehicle_type | Truck, Pickup, Tractor, Car |
| loan_amount | Amount sanctioned (₹) |
| tenure_months | 24 / 36 / 48 months |
| emi | Monthly instalment (₹) |
| amount_due | EMI due including any past dues (₹) |
| amount_collected | Amount collected this cycle (₹) |
| dpd | Days past due (0 = paying on time) |

Code: [`collection_analysis.py`](collection_analysis.py)

---

## Portfolio summary

| Active loans | Portfolio | Due this cycle | Collected | Collection efficiency | Loans in default |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 300 | ₹23.31 crore | ₹118.0 lakh | ₹91.6 lakh | **77.7%** | **19.0%** |

## Findings

### 1. DPD buckets

| Bucket | Loans | Share | Overdue (₹ lakh) |
|---|---:|---:|---:|
| Current | 243 | 81.0% | 0.0 |
| 1–30 DPD | 31 | 10.3% | 7.1 |
| 31–90 DPD | 19 | 6.3% | 11.7 |
| 90+ DPD (NPA) | 7 | 2.3% | 7.6 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"pie1": "#16a34a", "pie2": "#f59e0b", "pie3": "#ea580c", "pie4": "#dc2626", "pieStrokeColor": "#ffffff", "pieSectionTextColor": "#ffffff"}}}%%
pie title Loans by DPD bucket
    "Current" : 243
    "1-30 DPD" : 31
    "31-90 DPD" : 19
    "90+ DPD (NPA)" : 7
```

Only 26 loans (8.7%) are past 30 days, but they hold ₹19.3 lakh of the ₹26.4 lakh overdue. Recovering these few accounts matters most.

### 2. Branch scorecard

| Branch | Loans | Collection efficiency | Default rate | NPA rate |
|---|---:|---:|---:|---:|
| Sagar | 50 | **66.7%** | 26.0% | 6.0% |
| Betul | 37 | 72.6% | 21.6% | 2.7% |
| Bhopal | 97 | 80.4% | 14.4% | 2.1% |
| Chhindwara | 66 | 82.3% | 21.2% | 1.5% |
| Hoshangabad | 50 | 84.3% | 16.0% | 0.0% |

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#2563eb"}}}}%%
xychart-beta
    title "Collection efficiency by branch (%)"
    x-axis [Sagar, Betul, Bhopal, Chhindwara, Hoshangabad]
    y-axis "Efficiency %" 0 --> 100
    bar [66.7, 72.6, 80.4, 82.3, 84.3]
```

Sagar is the weakest branch on every measure: lowest efficiency, highest default rate and highest NPA rate.

### 3. Tractor and truck loans carry the most risk

| Vehicle type | Loans | Default rate | Avg loan (₹ lakh) |
|---|---:|---:|---:|
| Tractor | 61 | **26.2%** | 6.6 |
| Truck | 100 | 21.0% | 11.6 |
| Car | 38 | 18.4% | 5.9 |
| Pickup | 101 | 12.9% | 5.4 |

Tractor loans default twice as often as pickup loans, likely because farm income is seasonal. Trucks combine a high default rate with the largest loan size.

### 4. Priority follow-up list

The script produces the top 10 overdue accounts for the field team. The top 5 alone hold ₹8.2 lakh overdue, led by a Sagar truck loan at 161 DPD.

---

## Recommendations

1. **Sagar branch review:** daily tracking of 31+ DPD accounts and an extra field collection officer.
2. **Seasonal EMI option for tractors:** align EMIs with harvest months to reduce defaults.
3. **Early-bucket calling:** contact 1–30 DPD customers within the first week so they do not roll into 31–90.
4. **Truck loan checks:** tighter income and route verification at sanction, since these are the biggest tickets.

## How to run

```bash
pip install pandas
python collection_analysis.py
```

---

**Author:** Mitesh Kant Jha · [LinkedIn](https://www.linkedin.com/in/mitesh-kant-jha-8131261b8)
