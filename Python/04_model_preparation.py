# ============================================================
# MODEL PREPARATION
# ============================================================

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
import joblib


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

print("Dataset loaded successfully.")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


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

print(
    "Invalid credit scores:",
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
# 4. CREATE ZERO-INCOME FLAG
# ============================================================

df["zero_income_flag"] = (
    df["annual_income_inr"] == 0
).astype(int)

print(
    "Zero-income records:",
    df["zero_income_flag"].sum()
)


# ============================================================
# 5. SELECT FEATURES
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

print("\nFeature matrix:", X.shape)
print("Target:", y.shape)


# ============================================================
# 6. TRAIN / TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", X_train.shape[0])
print("Testing records:", X_test.shape[0])

print(
    "\nTraining default rate:",
    round(y_train.mean() * 100, 2),
    "%"
)

print(
    "Testing default rate:",
    round(y_test.mean() * 100, 2),
    "%"
)


# ============================================================
# 7. ENCODE CATEGORICAL FEATURES
# ============================================================

categorical_features = [
    "gender",
    "employment_type",
    "education_level",
    "state",
    "loan_purpose",
    "risk_grade"
]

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
    "zero_income_flag"
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(
                handle_unknown="ignore",
                sparse_output=False
            ),
            categorical_features
        ),
        (
            "numeric",
            "passthrough",
            numeric_features
        )
    ]
)


# ============================================================
# 8. TRANSFORM TRAINING AND TEST DATA
# ============================================================

X_train_processed = preprocessor.fit_transform(
    X_train
)

X_test_processed = preprocessor.transform(
    X_test
)

print(
    "\nTraining feature matrix:",
    X_train_processed.shape
)

print(
    "Testing feature matrix:",
    X_test_processed.shape
)


# ============================================================
# 9. SAVE PREPROCESSOR
# ============================================================

joblib.dump(
    preprocessor,
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\preprocessor.pkl"
)

print("\nPreprocessor saved successfully.")