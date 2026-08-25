# ============================================================
# FINAL RISK SCORING
# ============================================================

import pandas as pd
import numpy as np
import joblib


# ============================================================
# 1. FILE PATHS
# ============================================================

input_file = (
    r"C:\Users\THIS-PC\Desktop\Credit risk"
    r"\data\ml_loan_dataset.csv"
)

model_file = (
    r"C:\Users\THIS-PC\Desktop\Credit risk"
    r"\Python\logistic_regression_scaled.pkl"
)

output_file = (
    r"C:\Users\THIS-PC\Desktop\Credit risk"
    r"\reports\loan_risk_scores.csv"
)

summary_file = (
    r"C:\Users\THIS-PC\Desktop\Credit risk"
    r"\reports\risk_category_summary.csv"
)


# ============================================================
# 2. LOAD DATASET
# ============================================================

df = pd.read_csv(
    input_file,
    header=None
)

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

print("Dataset loaded successfully.")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# ============================================================
# 3. CONVERT NUMERIC COLUMNS
# ============================================================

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
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


# ============================================================
# 4. HANDLE INVALID CREDIT SCORES
# ============================================================

invalid_credit_score = (
    (df["credit_score"] < 300) |
    (df["credit_score"] > 850)
)

print(
    "\nInvalid credit scores:",
    invalid_credit_score.sum()
)

df.loc[
    invalid_credit_score,
    "credit_score"
] = np.nan

median_credit_score = df["credit_score"].median()

df["credit_score"] = df[
    "credit_score"
].fillna(median_credit_score)

print(
    "Median credit score used:",
    median_credit_score
)


# ============================================================
# 5. CREATE ZERO-INCOME FLAG
# ============================================================

df["zero_income_flag"] = (
    df["annual_income_inr"] == 0
).astype(int)

print(
    "Zero-income records:",
    df["zero_income_flag"].sum()
)


# ============================================================
# 6. DEFINE MODEL FEATURES
# ============================================================

features = [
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
    "zero_income_flag"
]

X = df[features]


# ============================================================
# 7. LOAD FINAL LOGISTIC REGRESSION MODEL
# ============================================================

model = joblib.load(model_file)

print("\nFinal model loaded successfully.")


# ============================================================
# 8. CALCULATE DEFAULT PROBABILITY
# ============================================================

df["default_probability"] = model.predict_proba(
    X
)[:, 1]

print("\nDefault probabilities calculated.")


# ============================================================
# 9. CREATE 0–100 RISK SCORE
# ============================================================

df["risk_score"] = (
    df["default_probability"] * 100
).round(2)


# ============================================================
# 10. CALCULATE RISK CATEGORY CUT-OFFS
# ============================================================

low_cutoff = df[
    "default_probability"
].quantile(0.60)

high_cutoff = df[
    "default_probability"
].quantile(0.90)

print("\n============================================================")
print("RISK SCORE CUT-OFFS")
print("============================================================")

print(
    "Low / Medium cutoff:",
    round(low_cutoff, 4)
)

print(
    "Medium / High cutoff:",
    round(high_cutoff, 4)
)


# ============================================================
# 11. CREATE RISK CATEGORIES
# ============================================================

def classify_risk(probability):

    if probability <= low_cutoff:
        return "Low Risk"

    elif probability <= high_cutoff:
        return "Medium Risk"

    else:
        return "High Risk"


df["risk_category"] = df[
    "default_probability"
].apply(classify_risk)


# ============================================================
# 12. CREATE MODEL PREDICTION
# ============================================================

# 0.50 is the original model operating threshold.
# We keep it separate from risk_category.

df["predicted_default"] = (
    df["default_probability"] >= 0.50
).astype(int)


# ============================================================
# 13. RISK CATEGORY DISTRIBUTION
# ============================================================

print("\n============================================================")
print("RISK CATEGORY DISTRIBUTION")
print("============================================================")

risk_counts = df[
    "risk_category"
].value_counts()

print(risk_counts)


print("\nRisk category percentage:")

risk_percentages = (
    df["risk_category"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print(risk_percentages)


# ============================================================
# 14. DEFAULT RATE BY RISK CATEGORY
# ============================================================

risk_analysis = (
    df.groupby("risk_category")
    .agg(
        loans=("loan_id", "count"),
        actual_defaults=("default_flag", "sum"),
        actual_default_rate=("default_flag", "mean"),
        average_risk_score=("risk_score", "mean"),
        average_default_probability=(
            "default_probability",
            "mean"
        )
    )
    .reindex(
        ["Low Risk", "Medium Risk", "High Risk"]
    )
)

risk_analysis[
    "actual_default_rate"
] = (
    risk_analysis[
        "actual_default_rate"
    ] * 100
)

risk_analysis[
    "average_default_probability"
] = (
    risk_analysis[
        "average_default_probability"
    ] * 100
)

print("\n============================================================")
print("DEFAULT RATE BY RISK CATEGORY")
print("============================================================")

print(
    risk_analysis.round(2)
)


# ============================================================
# 15. CREATE POWER BI-READY DATASET
# ============================================================

powerbi_columns = [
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
    "default_flag",
    "default_probability",
    "risk_score",
    "risk_category",
    "predicted_default",
    "zero_income_flag"
]

powerbi_df = df[powerbi_columns].copy()


# ============================================================
# 16. ROUND MODEL OUTPUTS
# ============================================================

powerbi_df[
    "default_probability"
] = (
    powerbi_df[
        "default_probability"
    ] * 100
).round(2)

powerbi_df[
    "risk_score"
] = powerbi_df[
    "risk_score"
].round(2)


# ============================================================
# 17. SAVE POWER BI DATASET
# ============================================================

powerbi_df.to_csv(
    output_file,
    index=False
)

print("\n============================================================")
print("POWER BI DATASET SAVED")
print("============================================================")

print(output_file)

print(
    "Rows saved:",
    powerbi_df.shape[0]
)

print(
    "Columns saved:",
    powerbi_df.shape[1]
)


# ============================================================
# 18. SAVE RISK SUMMARY
# ============================================================

risk_analysis.to_csv(
    summary_file
)

print("\nRisk summary saved:")
print(summary_file)


# ============================================================
# 19. FINAL CHECK
# ============================================================

print("\n============================================================")
print("FINAL RISK SCORING COMPLETE")
print("============================================================")

print(
    "Total loans:",
    len(powerbi_df)
)

print(
    "Low Risk:",
    (powerbi_df["risk_category"] == "Low Risk").sum()
)

print(
    "Medium Risk:",
    (powerbi_df["risk_category"] == "Medium Risk").sum()
)

print(
    "High Risk:",
    (powerbi_df["risk_category"] == "High Risk").sum()
)

print(
    "\nDefault rate:",
    round(
        powerbi_df["default_flag"].mean() * 100,
        2
    ),
    "%"
)

print("\nDone.")