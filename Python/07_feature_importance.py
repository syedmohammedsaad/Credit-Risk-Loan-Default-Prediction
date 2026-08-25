# ============================================================
# RANDOM FOREST FEATURE IMPORTANCE
# ============================================================

import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder


# ============================================================
# 1. LOAD DATASET
# ============================================================

file_path = r"C:\Users\THIS-PC\Desktop\Credit risk\data\ml_loan_dataset.csv"

df = pd.read_csv(file_path, header=None)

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

df["credit_score"] = df["credit_score"].fillna(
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
# 6. LOAD PREPROCESSOR AND MODEL
# ============================================================

preprocessor = joblib.load(
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\preprocessor.pkl"
)

model = joblib.load(
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\random_forest_model.pkl"
)


# ============================================================
# 7. GET FEATURE NAMES
# ============================================================

feature_names = preprocessor.get_feature_names_out()


# ============================================================
# 8. FEATURE IMPORTANCE
# ============================================================

importance = model.feature_importances_

feature_importance = pd.DataFrame({
    "feature": feature_names,
    "importance": importance
})

feature_importance = feature_importance.sort_values(
    by="importance",
    ascending=False
)

print("\n============================================================")
print("TOP 20 RANDOM FOREST FEATURES")
print("============================================================")

print(
    feature_importance.head(20).to_string(index=False)
)


# ============================================================
# 9. SAVE FEATURE IMPORTANCE
# ============================================================

feature_importance.to_csv(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\feature_importance.csv",
    index=False
)

print("\nFeature importance saved successfully.")