# ============================================================
# LOGISTIC REGRESSION MODEL
# ============================================================

import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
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

print("\nNumeric columns converted.")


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
].fillna(
    median_credit_score
)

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
# 5. DEFINE FEATURES AND TARGET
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
    "Training default rate:",
    round(y_train.mean() * 100, 2),
    "%"
)

print(
    "Testing default rate:",
    round(y_test.mean() * 100, 2),
    "%"
)


# ============================================================
# 7. DEFINE CATEGORICAL AND NUMERIC FEATURES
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
# 8. ONE-HOT ENCODING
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
            "passthrough",
            numeric_features
        )
    ]
)

X_train_processed = preprocessor.fit_transform(
    X_train
)

X_test_processed = preprocessor.transform(
    X_test
)

print(
    "\nProcessed training features:",
    X_train_processed.shape
)

print(
    "Processed testing features:",
    X_test_processed.shape
)


# ============================================================
# 9. TRAIN LOGISTIC REGRESSION
# ============================================================

print("\nTraining Logistic Regression...")

model = LogisticRegression(
    class_weight="balanced",
    max_iter=2000,
    random_state=42
)

model.fit(
    X_train_processed,
    y_train
)

print("Logistic Regression training completed.")


# ============================================================
# 10. MAKE PREDICTIONS
# ============================================================

y_pred = model.predict(
    X_test_processed
)

y_probability = model.predict_proba(
    X_test_processed
)[:, 1]


# ============================================================
# 11. CALCULATE PERFORMANCE METRICS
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
# 12. DISPLAY MODEL PERFORMANCE
# ============================================================

print("\n============================================================")
print("LOGISTIC REGRESSION MODEL PERFORMANCE")
print("============================================================")

print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")
print(f"ROC-AUC  : {roc_auc:.4f}")


# ============================================================
# 13. CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(
    y_test,
    y_pred
)

print("\nConfusion Matrix:")
print(cm)


# ============================================================
# 14. CLASSIFICATION REPORT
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
# 15. SAVE MODEL AND PREPROCESSOR
# ============================================================

joblib.dump(
    model,
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\logistic_regression_model.pkl"
)

joblib.dump(
    preprocessor,
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\logistic_preprocessor.pkl"
)

print("\nModel saved successfully.")
print("Preprocessor saved successfully.")


# ============================================================
# 16. SAVE PERFORMANCE RESULTS
# ============================================================

results = pd.DataFrame({
    "Model": ["Logistic Regression"],
    "Accuracy": [accuracy],
    "Precision": [precision],
    "Recall": [recall],
    "F1_Score": [f1],
    "ROC_AUC": [roc_auc]
})

results.to_csv(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\logistic_regression_results.csv",
    index=False
)

print("Performance results saved successfully.")