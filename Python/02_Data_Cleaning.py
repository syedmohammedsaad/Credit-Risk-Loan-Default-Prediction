# ============================================================
# DATA CLEANING & PREPROCESSING
# ============================================================

import pandas as pd
import numpy as np

# Load ML dataset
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
print("Dataset loaded successfully.")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# ============================================================
# CONVERT NUMERIC COLUMNS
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
    df[column] = pd.to_numeric(df[column], errors="coerce")

print("\nNumeric columns converted successfully.")

# ============================================================
# CHECK DATA TYPES AFTER CONVERSION
# ============================================================

print(df.dtypes)

# ============================================================
# CHECK MISSING VALUES
# ============================================================

print("\nMissing values:")
print(df.isnull().sum())

# ============================================================
# IDENTIFY INVALID CREDIT SCORES
# ============================================================

invalid_credit_score = (
    (df["credit_score"] < 300) |
    (df["credit_score"] > 850)
)

print(
    "\nInvalid credit score records:",
    invalid_credit_score.sum()
)

# ============================================================
# HANDLE INVALID CREDIT SCORES
# ============================================================

df.loc[invalid_credit_score, "credit_score"] = np.nan

print(
    "Invalid credit scores converted to missing values."
)

# ============================================================
# CHECK ZERO-INCOME RECORDS
# ============================================================

zero_income = (df["annual_income_inr"] == 0)

print(
    "\nZero-income records:",
    zero_income.sum()
)

# ============================================================
# HANDLE MISSING CREDIT SCORES
# ============================================================

median_credit_score = df["credit_score"].median()

print("\nMedian credit score:", median_credit_score)

df["credit_score"] = df["credit_score"].fillna(median_credit_score)

print(
    "Missing credit scores after treatment:",
    df["credit_score"].isnull().sum()
)

# ============================================================
# CREATE ZERO-INCOME FLAG
# ============================================================

df["zero_income_flag"] = (
    df["annual_income_inr"] == 0
).astype(int)

print(
    "\nZero-income flag created."
)

print(
    df["zero_income_flag"].value_counts()
)

# ============================================================
# VERIFY TARGET VARIABLE
# ============================================================

print("\nDefault distribution:")
print(df["default_flag"].value_counts())

print("\nDefault percentage:")
print(
    df["default_flag"].value_counts(normalize=True) * 100
)