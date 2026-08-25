
# Import required libraries
import pandas as pd
import numpy as np

# ============================================================
# LOAD ML DATASET
# ============================================================

file_path = r"C:\Users\THIS-PC\Desktop\Credit risk\data\ml_loan_dataset.csv"


df = pd.read_csv(file_path, header=None)
print("Dataset loaded successfully.")

# ============================================================
# CHECK DATASET SIZE
# ============================================================

print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# ============================================================
# PREVIEW DATA
# ============================================================

print(df.head())

# ============================================================
# CHECK COLUMN NAMES
# ============================================================

print(df.columns.tolist())

# ============================================================
# CHECK DATA TYPES
# ============================================================

print(df.dtypes)

# ============================================================
# CHECK MISSING VALUES
# ============================================================

print(df.isnull().sum())

# ============================================================
# CHECK MISSING VALUES
# ============================================================

print(df.isnull().sum())

# ============================================================
# CHECK DEFAULT TARGET DISTRIBUTION
# ============================================================

print("\nDefault counts:")
print(df["default_flag"].value_counts())

print("\nDefault percentage:")
print(df["default_flag"].value_counts(normalize=True) * 100)