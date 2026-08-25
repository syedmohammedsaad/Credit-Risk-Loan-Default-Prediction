# ============================================================
# SCALED LOGISTIC REGRESSION
# ============================================================

import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)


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

median_credit_score = df["credit_score"].median()

df["credit_score"] = df[
    "credit_score"
].fillna(median_credit_score)


# ============================================================
# 4. CREATE ZERO-INCOME FLAG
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
# 7. DEFINE FEATURES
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


# ============================================================
# 8. PREPROCESSING
# ============================================================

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
            StandardScaler(),
            numeric_features
        )
    ]
)


# ============================================================
# 9. CREATE LOGISTIC REGRESSION PIPELINE
# ============================================================

pipeline = Pipeline(
    steps=[
        (
            "preprocessor",
            preprocessor
        ),
        (
            "model",
            LogisticRegression(
                class_weight="balanced",
                max_iter=5000,
                solver="lbfgs",
                random_state=42
            )
        )
    ]
)


# ============================================================
# 10. TRAIN MODEL
# ============================================================

print("\nTraining scaled Logistic Regression...")

pipeline.fit(
    X_train,
    y_train
)

print("Scaled Logistic Regression training completed.")


# ============================================================
# 11. PREDICTIONS
# ============================================================

y_pred = pipeline.predict(
    X_test
)

y_probability = pipeline.predict_proba(
    X_test
)[:, 1]


# ============================================================
# 12. PERFORMANCE METRICS
# ============================================================

accuracy = accuracy_score(
    y_test,
    y_pred
)

precision = precision_score(
    y_test,
    y_pred,
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    zero_division=0
)

roc_auc = roc_auc_score(
    y_test,
    y_probability
)


# ============================================================
# 13. DISPLAY RESULTS
# ============================================================

print("\n============================================================")
print("SCALED LOGISTIC REGRESSION PERFORMANCE")
print("============================================================")

print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")
print(f"ROC-AUC  : {roc_auc:.4f}")


# ============================================================
# 14. CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(
    y_test,
    y_pred
)

print("\nConfusion Matrix:")
print(cm)


# ============================================================
# 15. CLASSIFICATION REPORT
# ============================================================

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=[
            "Non-Default",
            "Default"
        ],
        zero_division=0
    )
)


# ============================================================
# 16. SAVE MODEL
# ============================================================

joblib.dump(
    pipeline,
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\logistic_regression_scaled.pkl"
)

print("\nScaled Logistic Regression model saved successfully.")


# ============================================================
# 17. SAVE RESULTS
# ============================================================

results = pd.DataFrame({
    "Model": ["Scaled Logistic Regression"],
    "Accuracy": [accuracy],
    "Precision": [precision],
    "Recall": [recall],
    "F1_Score": [f1],
    "ROC_AUC": [roc_auc]
})

results.to_csv(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\scaled_logistic_results.csv",
    index=False
)

print("Results saved successfully.")