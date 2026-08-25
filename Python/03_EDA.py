# ============================================================
# EXPLORATORY DATA ANALYSIS
# ============================================================

import pandas as pd
import numpy as np

# Load ML dataset
file_path = r"C:\Users\THIS-PC\Desktop\Credit risk\data\ml_loan_dataset.csv"

df = pd.read_csv(file_path, header=None)

# Set column names
df.columns = [
    "loan_id",
    "customer_id",
    "age",
    "gender",
    "employment_type",
    "employment_length_years",
    "annual_income_inr",
    "education_level",
    "state",
    "credit_score",
    "credit_utilization",
    "num_delinquencies",
    "loan_amount_inr",
    "loan_term_months",
    "interest_rate_pct",
    "loan_purpose",
    "risk_grade",
    "default_flag"
]

# Convert numeric columns
numeric_columns = [
    "age",
    "employment_length_years",
    "annual_income_inr",
    "credit_score",
    "credit_utilization",
    "num_delinquencies",
    "loan_amount_inr",
    "loan_term_months",
    "interest_rate_pct",
    "default_flag"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Handle invalid credit scores
invalid_credit_score = (
    (df["credit_score"] < 300) |
    (df["credit_score"] > 850)
)

df.loc[invalid_credit_score, "credit_score"] = np.nan

median_credit_score = df["credit_score"].median()

df["credit_score"] = df["credit_score"].fillna(
    median_credit_score
)

# Create zero-income flag
df["zero_income_flag"] = (
    df["annual_income_inr"] == 0
).astype(int)

print("EDA dataset loaded successfully.")
print("Rows:", df.shape[0])

# ============================================================
# DEFAULT RATE BY CREDIT SCORE BAND
# ============================================================

df["credit_score_band"] = pd.cut(
    df["credit_score"],
    bins=[0, 650, 750, 850],
    labels=["High Risk", "Medium Risk", "Low Risk"]
)

credit_score_analysis = (
    df.groupby("credit_score_band", observed=False)
      .agg(
          loans=("loan_id", "count"),
          defaults=("default_flag", "sum"),
          default_rate=("default_flag", "mean")
      )
)

credit_score_analysis["default_rate"] *= 100

print("\nDefault rate by credit score:")
print(credit_score_analysis)

# ============================================================
# DEFAULT RATE BY CREDIT UTILIZATION
# ============================================================

df["utilization_band"] = pd.cut(
    df["credit_utilization"],
    bins=[0, 0.30, 0.50, 0.70, 1.00],
    labels=["Low", "Moderate", "High", "Very High"],
    include_lowest=True
)

utilization_analysis = (
    df.groupby("utilization_band", observed=False)
      .agg(
          loans=("loan_id", "count"),
          defaults=("default_flag", "sum"),
          default_rate=("default_flag", "mean")
      )
)

utilization_analysis["default_rate"] *= 100

print("\nDefault rate by credit utilization:")
print(utilization_analysis)

# ============================================================
# DEFAULT RATE BY DELINQUENCY HISTORY
# ============================================================

delinquency_analysis = (
    df.groupby("num_delinquencies")
      .agg(
          loans=("loan_id", "count"),
          defaults=("default_flag", "sum"),
          default_rate=("default_flag", "mean")
      )
)

delinquency_analysis["default_rate"] *= 100

print("\nDefault rate by number of delinquencies:")
print(delinquency_analysis)

# ============================================================
# CHART 1 — DEFAULT RATE BY CREDIT SCORE
# ============================================================

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

plt.bar(
    credit_score_analysis.index.astype(str),
    credit_score_analysis["default_rate"]
)

plt.title("Default Rate by Credit Score Band")
plt.xlabel("Credit Score Band")
plt.ylabel("Default Rate (%)")

plt.tight_layout()

plt.savefig(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\default_rate_credit_score.png"
)

plt.show()
plt.close()

# ============================================================
# CHART 2 — DEFAULT RATE BY CREDIT UTILIZATION
# ============================================================

plt.figure(figsize=(8, 5))

plt.bar(
    utilization_analysis.index.astype(str),
    utilization_analysis["default_rate"]
)

plt.title("Default Rate by Credit Utilization")
plt.xlabel("Credit Utilization Band")
plt.ylabel("Default Rate (%)")

plt.tight_layout()

plt.savefig(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\default_rate_utilization.png"
)

plt.show()
plt.close()

# ============================================================
# CHART 3 — DEFAULT RATE BY DELINQUENCY HISTORY
# ============================================================

plt.figure(figsize=(8, 5))

plt.bar(
    delinquency_analysis.index.astype(str),
    delinquency_analysis["default_rate"]
)

plt.title("Default Rate by Previous Delinquencies")
plt.xlabel("Number of Previous Delinquencies")
plt.ylabel("Default Rate (%)")

plt.tight_layout()

plt.savefig(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\default_rate_delinquency.png"
)

plt.show()
plt.close()

# ============================================================
# CORRELATION WITH LOAN DEFAULT
# ============================================================

numeric_features = [
    "age",
    "employment_length_years",
    "annual_income_inr",
    "credit_score",
    "credit_utilization",
    "num_delinquencies",
    "loan_amount_inr",
    "loan_term_months",
    "interest_rate_pct",
    "zero_income_flag",
    "default_flag"
]

correlation = (
    df[numeric_features]
    .corr()["default_flag"]
    .sort_values(ascending=False)
)

print("\nCorrelation with default:")
print(correlation)

# ============================================================
# VISUALIZATION — CORRELATION WITH DEFAULT
# ============================================================

import matplotlib.pyplot as plt

# Remove the target itself from the chart
correlation_for_plot = correlation.drop("default_flag")

plt.figure(figsize=(9, 6))

plt.barh(
    correlation_for_plot.index,
    correlation_for_plot.values
)

plt.title("Correlation of Numeric Features with Loan Default")
plt.xlabel("Correlation with Default")
plt.ylabel("Feature")

plt.tight_layout()

plt.savefig(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\correlation_with_default.png"
)

plt.show()
plt.close()

