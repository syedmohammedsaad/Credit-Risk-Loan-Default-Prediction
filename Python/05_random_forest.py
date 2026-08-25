# ============================================================
# RANDOM FOREST TRAINING
# ============================================================

import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier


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
# 6. TRAIN / TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training records:", X_train.shape[0])
print("Testing records:", X_test.shape[0])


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

X_train_processed = preprocessor.fit_transform(X_train)

X_test_processed = preprocessor.transform(X_test)

print("Processed training features:", X_train_processed.shape)
print("Processed testing features:", X_test_processed.shape)


# ============================================================
# 8. TRAIN RANDOM FOREST
# ============================================================

print("\nTraining Random Forest...")

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    min_samples_leaf=5,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(
    X_train_processed,
    y_train
)

print("Random Forest training completed.")


# ============================================================
# 9. SAVE MODEL
# ============================================================

joblib.dump(
    model,
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\random_forest_model.pkl"
)

joblib.dump(
    preprocessor,
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\preprocessor.pkl"
)

print("Model saved successfully.")
print("Preprocessor saved successfully.")