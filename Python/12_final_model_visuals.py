# ============================================================
# FINAL MODEL VISUALIZATIONS
# ============================================================

import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
    roc_curve,
    roc_auc_score,
    precision_recall_curve
)


# ============================================================
# 1. LOAD DATA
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
# 2. NUMERIC CONVERSION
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
# 3. HANDLE CREDIT SCORES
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
# 7. LOAD FINAL MODEL
# ============================================================

model = joblib.load(
    r"C:\Users\THIS-PC\Desktop\Credit risk\Python\logistic_regression_scaled.pkl"
)


# ============================================================
# 8. PREDICTIONS
# ============================================================

y_pred = model.predict(X_test)

y_probability = model.predict_proba(
    X_test
)[:, 1]


# ============================================================
# 9. CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(
    y_test,
    y_pred
)

plt.figure(figsize=(7, 6))

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=[
        "Non-Default",
        "Default"
    ]
)

disp.plot()

plt.title("Confusion Matrix — Final Model")
plt.tight_layout()

plt.savefig(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\final_confusion_matrix.png"
)

plt.show()
plt.close()


# ============================================================
# 10. ROC CURVE
# ============================================================

fpr, tpr, thresholds = roc_curve(
    y_test,
    y_probability
)

roc_auc = roc_auc_score(
    y_test,
    y_probability
)

plt.figure(figsize=(8, 6))

plt.plot(
    fpr,
    tpr,
    label=f"Scaled Logistic Regression (AUC = {roc_auc:.3f})"
)

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--"
)

plt.title("ROC Curve — Final Model")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")

plt.legend()

plt.tight_layout()

plt.savefig(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\final_roc_curve.png"
)

plt.show()
plt.close()


# ============================================================
# 11. PRECISION-RECALL CURVE
# ============================================================

precision, recall, thresholds_pr = precision_recall_curve(
    y_test,
    y_probability
)

plt.figure(figsize=(8, 6))

plt.plot(
    recall,
    precision
)

plt.title("Precision-Recall Curve — Final Model")
plt.xlabel("Recall")
plt.ylabel("Precision")

plt.tight_layout()

plt.savefig(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\final_precision_recall_curve.png"
)

plt.show()
plt.close()


print("\n============================================================")
print("FINAL MODEL VISUALIZATIONS CREATED")
print("============================================================")

print("Confusion matrix saved.")
print("ROC curve saved.")
print("Precision-Recall curve saved.")