# ============================================================
# THRESHOLD ANALYSIS
# ============================================================

import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)


# ============================================================
# 1. LOAD DATASET
# ============================================================

file_path = r"C:\Users\THIS-PC\Desktop\Credit risk\data\ml_loan_dataset.csv"

df = pd.read_csv(
    file_path,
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


# ============================================================
# 2. CONVERT NUMERIC COLUMNS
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
# 3. HANDLE INVALID CREDIT SCORES
# ============================================================

invalid_credit_score = (
    (df["credit_score"] < 300) |
    (df["credit_score"] > 850)
)

df.loc[
    invalid_credit_score,
    "credit_score"
] = np.nan

df["credit_score"] = df[
    "credit_score"
].fillna(
    df["credit_score"].median()
)


# ============================================================
# 4. ZERO-INCOME FLAG
# ============================================================

df["zero_income_flag"] = (
    df["annual_income_inr"] == 0
).astype(int)


# ============================================================
# 5. FEATURES AND TARGET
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

y = df["default_flag"]


# ============================================================
# 6. SAME TRAIN / TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ============================================================
# 7. LOAD SCALED LOGISTIC MODEL
# ============================================================

model = joblib.load(
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\logistic_regression_scaled.pkl"
)


# ============================================================
# 8. GET DEFAULT PROBABILITIES
# ============================================================

probabilities = model.predict_proba(
    X_test
)[:, 1]

roc_auc = roc_auc_score(
    y_test,
    probabilities
)

print("\nROC-AUC:", round(roc_auc, 4))


# ============================================================
# 9. TEST DIFFERENT THRESHOLDS
# ============================================================

thresholds = [
    0.20,
    0.25,
    0.30,
    0.35,
    0.40,
    0.45,
    0.50,
    0.55,
    0.60
]

results = []

for threshold in thresholds:

    predictions = (
        probabilities >= threshold
    ).astype(int)

    precision = precision_score(
        y_test,
        predictions,
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predictions,
        zero_division=0
    )

    results.append({
        "Threshold": threshold,
        "Precision": precision,
        "Recall": recall,
        "F1_Score": f1
    })


# ============================================================
# 10. DISPLAY RESULTS
# ============================================================

results_df = pd.DataFrame(results)

print("\n============================================================")
print("THRESHOLD ANALYSIS")
print("============================================================")

print(
    results_df.to_string(index=False)
)


# ============================================================
# 11. BEST F1 THRESHOLD
# ============================================================

best_row = results_df.loc[
    results_df["F1_Score"].idxmax()
]

print("\n============================================================")
print("BEST F1 THRESHOLD")
print("============================================================")

print(
    "Threshold:",
    best_row["Threshold"]
)

print(
    "Precision:",
    round(best_row["Precision"], 4)
)

print(
    "Recall:",
    round(best_row["Recall"], 4)
)

print(
    "F1 Score:",
    round(best_row["F1_Score"], 4)
)


# ============================================================
# 12. SAVE RESULTS
# ============================================================

results_df.to_csv(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\threshold_analysis.csv",
    index=False
)

print("\nThreshold analysis saved successfully.")