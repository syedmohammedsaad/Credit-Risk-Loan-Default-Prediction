# ============================================================
# MODEL COMPARISON
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# Model results
# ------------------------------------------------------------

results = pd.DataFrame({
    "Model": [
        "Random Forest",
        "Logistic Regression",
        "Scaled Logistic Regression"
    ],
    "Accuracy": [
        0.7017,
        0.5930,
        0.6111
    ],
    "Precision": [
        0.1302,
        0.1156,
        0.1262
    ],
    "Recall": [
        0.4326,
        0.5594,
        0.5920
    ],
    "F1_Score": [
        0.2001,
        0.1917,
        0.2080
    ],
    "ROC_AUC": [
        0.6223,
        0.6104,
        0.6403
    ]
})

# ------------------------------------------------------------
# Display comparison
# ------------------------------------------------------------

print("\n============================================================")
print("MODEL COMPARISON")
print("============================================================")

print(
    results.to_string(index=False)
)

# ------------------------------------------------------------
# Best models
# ------------------------------------------------------------

best_f1 = results.loc[
    results["F1_Score"].idxmax()
]

best_auc = results.loc[
    results["ROC_AUC"].idxmax()
]

best_recall = results.loc[
    results["Recall"].idxmax()
]

print("\n============================================================")
print("BEST RESULTS")
print("============================================================")

print(
    "Best F1 Model:",
    best_f1["Model"],
    "->",
    round(best_f1["F1_Score"], 4)
)

print(
    "Best ROC-AUC Model:",
    best_auc["Model"],
    "->",
    round(best_auc["ROC_AUC"], 4)
)

print(
    "Best Recall Model:",
    best_recall["Model"],
    "->",
    round(best_recall["Recall"], 4)
)

# ------------------------------------------------------------
# Save comparison
# ------------------------------------------------------------

results.to_csv(
    r"C:\Users\THIS-PC\Desktop\Credit risk\reports\model_comparison.csv",
    index=False
)

print("\nModel comparison saved successfully.")