> **Recruiter quick view**  
> Loan-level risk analysis, classification modelling and risk reporting.  
> **Core stack:** Python · MySQL · scikit-learn · Power BI  
> **Project type:** Portfolio / learning project. See the sections below for dataset provenance, implementation details, setup and limitations.  
> **Author:** Syed Mohammed Saad · [Portfolio](https://syedmohammedsaad.github.io) · [GitHub](https://github.com/syedmohammedsaad)

---

# 💳 Credit Risk & Loan Default Prediction

 

> An end-to-end **Credit Risk Analytics and Loan Default Prediction** project using **MySQL, Python, Machine Learning, and Power BI**.

 


---

 

## 📌 Project Overview

 

This project develops an end-to-end credit-risk analytics solution using **80,000 loan records**.

 

The workflow covers:

 

**MySQL → Data Validation → Python Cleaning → EDA → Machine Learning → Model Evaluation → Risk Scoring → Power BI**

 

### Business Questions

- Which borrowers are more likely to default?

- How does credit score affect default risk?

- Does higher credit utilization correspond to higher default?

- How does delinquency history affect repayment risk?

- Which loan purposes have higher default rates?

- Which borrower segments require additional monitoring?

- Which loans should be prioritized for risk review?

 

---

 

# 🎯 Objectives

 

1. Validate loan data using SQL.

2. Perform data-quality checks.

3. Clean and prepare data using Python.

4. Perform exploratory data analysis.

5. Identify important risk factors.

6. Train multiple classification models.

7. Compare model performance.

8. Select a final model.

9. Generate default probabilities.

10. Create 0–100 risk scores.

11. Segment loans into Low, Medium, and High Risk.

12. Build an interactive Power BI dashboard.

13. Provide business recommendations.

 

---

 

# 📁 Dataset

 

| Metric | Value |

|---|---:|

| Total Loans | **80,000** |

| Original Features | **18** |

| Non-Default Loans | **73,100** |

| Default Loans | **6,900** |

| Default Rate | **8.63%** |

 

### Target

 

```text

default_flag

0 = Non-Default

1 = Default

```

 

### Features

 

| Feature | Description |

|---|---|

| `loan_id` | Unique loan identifier |

| `customer_id` | Customer identifier |

| `age` | Borrower age |

| `gender` | Borrower gender |

| `employment_type` | Employment category |

| `employment_length_years` | Employment length |

| `annual_income_inr` | Annual income |

| `education_level` | Education level |

| `state` | Borrower state |

| `credit_score` | Credit score |

| `credit_utilization` | Credit utilization |

| `num_delinquencies` | Previous delinquencies |

| `loan_amount_inr` | Loan amount |

| `loan_term_months` | Loan duration |

| `interest_rate_pct` | Interest rate |

| `loan_purpose` | Loan purpose |

| `risk_grade` | Risk grade |

| `default_flag` | Default target |

 

---

 

# 🛠️ Technologies

 

| Technology | Purpose |

|---|---|

| **MySQL** | Data loading, validation and SQL analysis |

| **Python** | Cleaning, EDA, machine learning and risk scoring |

| **Pandas** | Data manipulation |

| **NumPy** | Numerical processing |

| **Scikit-learn** | Machine learning |

| **Matplotlib** | Visualization |

| **Joblib** | Model persistence |

| **Power BI** | Interactive dashboard |

| **VS Code** | Development |

 

---

 

# 🗄️ SQL Analysis

 

SQL was used for initial validation, business analysis, risk analysis, data-quality checks, and machine-learning dataset preparation.

 

### SQL files

 

| File | Purpose |

|---|---|

| `01_Data_Import_Validation.sql` | Data import and validation |

| `02_Business_Analysis.sql` | Business-level analysis |

| `03_Risk_Analysis.sql` | Credit-risk analysis |

| `04_Data_Quality_Analysis.sql` | Data-quality checks |

| `04B_ML_Dataset_Preparation.sql` | ML dataset preparation |

 

SQL checks included:

 

- Row counts

- Data structure

- Missing values

- Duplicate checks

- Invalid values

- Default counts

- Default percentages

- Customer and loan analysis

- Risk aggregations

 

---

 

# 🧹 Data Cleaning

 

## Invalid Credit Scores

 

**1,311 invalid credit-score records** were identified.

 

Credit scores outside **300–850** were treated as invalid.

 

**Median credit score = 738**

 

Invalid values were replaced using the median.

 

Final missing credit scores:

 

**0**

 

## Zero-Income Records

 

**613 zero-income records** were identified.

 

Instead of deleting them, the project created:

 

```text

zero_income_flag

```

 

This preserves the records while allowing the model to identify zero-income observations.

 

---

 

# 🔎 Exploratory Data Analysis

 

## Credit Utilization

 

| Utilization | Default Rate |

|---|---:|

| Low | **6.58%** |

| Moderate | **9.16%** |

| High | **11.16%** |

| Very High | **14.87%** |

 

Higher utilization was associated with higher observed default rates.

 

![Default Rate by Credit Utilization](Reports/default_rate_utilization.png)

 

---

 

## Delinquency History

 

| Delinquencies | Default Rate |

|---:|---:|

| 0 | **7.94%** |

| 1 | **11.76%** |

| 2 | **17.76%** |

| 3 | **23.81%** |

| 4 | **0.00%** |

 

Default rates generally increased with delinquency history. The 4-delinquency category contains only one observation and should not be interpreted as a meaningful trend.

 

![Default Rate by Delinquency](Reports/default_rate_delinquency.png)

 

---

 

## Credit Score

 

| Credit Score Band | Default Rate |

|---|---:|

| High Risk | **22.08%** |

| Medium Risk | **9.96%** |

| Low Risk | **6.21%** |

 

Lower credit scores were associated with higher observed default rates.

 

![Default Rate by Credit Score](Reports/default_rate_credit_score.png)

 

---

 

## Correlation With Default

 

| Feature | Correlation |

|---|---:|

| Interest Rate | **0.0917** |

| Credit Utilization | **0.0738** |

| Number of Delinquencies | **0.0597** |

| Credit Score | **-0.0949** |

| Loan Term | **0.0087** |

| Age | **0.0083** |

| Employment Length | **-0.0057** |

| Zero Income Flag | **-0.0071** |

| Loan Amount | **-0.0104** |

| Annual Income | **-0.0190** |

 

![Correlation With Default](Reports/correlation_with_default.png)

 

> Correlation indicates association, not causation.

 

---

 

# 🤖 Machine Learning

 

Three models were evaluated:

 

1. Random Forest

2. Logistic Regression

3. Scaled Logistic Regression

 

## Train/Test Split

 

| Dataset | Records |

|---|---:|

| Training | **64,000** |

| Testing | **16,000** |

 

An **80/20 stratified split** was used so the default distribution remained consistent.

 

Training default rate: **8.62%**

 

Testing default rate: **8.62%**

 

---

 

# 🌲 Random Forest

 

| Metric | Result |

|---|---:|

| Accuracy | **70.17%** |

| Precision | **13.02%** |

| Recall | **43.26%** |

| F1 Score | **20.01%** |

| ROC-AUC | **0.6223** |

 

Confusion Matrix:

 

```text

                    Predicted

                  Non-Default  Default

 

Actual Non-Default   10,631     3,989

Actual Default          783       597

```

 

---

 

# 📉 Logistic Regression

 

| Metric | Result |

|---|---:|

| Accuracy | **59.30%** |

| Precision | **11.56%** |

| Recall | **55.94%** |

| F1 Score | **19.17%** |

| ROC-AUC | **0.6104** |

 

---

 

# 📊 Scaled Logistic Regression

 

| Metric | Result |

|---|---:|

| Accuracy | **61.11%** |

| Precision | **12.62%** |

| Recall | **59.20%** |

| F1 Score | **20.80%** |

| ROC-AUC | **0.6403** |

 

---

 

# 🏆 Model Comparison

 

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |

|---|---:|---:|---:|---:|---:|

| Random Forest | 70.17% | 13.02% | 43.26% | 20.01% | 0.6223 |

| Logistic Regression | 59.30% | 11.56% | 55.94% | 19.17% | 0.6104 |

| **Scaled Logistic Regression** | **61.11%** | **12.62%** | **59.20%** | **20.80%** | **0.6403** |

 

## Selected Model

 

**Scaled Logistic Regression**

 

Reasons:

 

- Best ROC-AUC: **0.6403**

- Best Recall: **59.20%**

- Best F1 Score: **20.80%**

 

Because only **8.63%** of loans are defaults, accuracy alone was not used as the main selection criterion.

 

---

 

# 🌲 Random Forest Feature Importance

 

| Rank | Feature | Importance |

|---:|---|---:|

| 1 | Credit Utilization | **13.94%** |

| 2 | Credit Score | **12.96%** |

| 3 | Interest Rate | **12.65%** |

| 4 | Loan Amount | **7.39%** |

| 5 | Annual Income | **7.35%** |

| 6 | Employment Length | **6.28%** |

| 7 | Age | **5.49%** |

| 8 | Number of Delinquencies | **4.36%** |

| 9 | Loan Term | **2.94%** |

 

These values represent model-based feature importance, not causality.

 

---

 

# 🎚️ Threshold Analysis

 

Different probability thresholds were tested.

 

Best F1 threshold:

 

**0.55**

 

| Metric | Result |

|---|---:|

| Precision | **14.23%** |

| Recall | **44.78%** |

| F1 Score | **21.60%** |

 

The **0.50 threshold** was retained for the primary risk-scoring workflow because it provides higher recall.

 

---

 

# 📉 Model Evaluation Visualizations

 

## Confusion Matrix

 

![Final Confusion Matrix](Reports/final_confusion_matrix.png)

 

## ROC Curve

 

Final ROC-AUC: **0.6403**

 

![Final ROC Curve](Reports/final_roc_curve.png)

 

## Precision-Recall Curve

 

The Precision-Recall curve is especially relevant because the default class represents only **8.63%** of the dataset.

 

![Final Precision Recall Curve](Reports/final_precision_recall_curve.png)

 

---

 

# 💯 Risk Scoring

 

The final model generates a probability of default for every loan.

 

```text

Risk Score = Default Probability × 100

```

 

Loans were divided into three distribution-based categories.

 

## Risk Category Distribution

 

| Risk Category | Loans | Portfolio Share |

|---|---:|---:|

| 🟢 Low Risk | **48,000** | **60%** |

| 🟡 Medium Risk | **24,000** | **30%** |

| 🔴 High Risk | **8,000** | **10%** |

 

## Risk Score Cutoffs

 

| Category | Score |

|---|---:|

| Low / Medium | **50.24** |

| Medium / High | **63.85** |

 

## Average Predicted Default Probability

 

| Risk Category | Average Predicted Probability |

|---|---:|

| 🟢 Low Risk | **38.80%** |

| 🟡 Medium Risk | **56.26%** |

| 🔴 High Risk | **69.75%** |

 

The increasing predicted probability across the categories shows that the model provides useful risk ranking, although overall discrimination is moderate.

 

---

 

# 📊 Power BI Dashboard

 

The project contains a **four-page Power BI dashboard**.

 

---

 

## 📄 Page 1 — Credit Risk Overview

 

### Purpose

 

Executive-level overview of the loan portfolio.

 

### Includes

 

- Total Loans

- Total Defaults

- Default Rate

- Default Rate by Risk Category

- Loan Portfolio by Risk Category

- Default Rate by Credit Score

- Default Rate by Credit Utilization

- Default Rate by Delinquencies

- State filter

- Risk Category filter

 

### Screenshot

 

![Credit Risk Overview](Images/Credit_Risk_Overview.png)

 

---

 

## 📄 Page 2 — Borrower & Loan Analysis

 

### Purpose

 

Analyzes default behavior across borrower and loan characteristics.

 

### Includes

 

- Default Rate by Loan Purpose

- Default Rate by Employment Type

- Default Rate by Education Level

- Default Rate by Age Group

- Default Rate by Loan Term

- Default Rate by Gender

- Loan Purpose filter

- Employment Type filter

 

### Screenshot

 

![Borrower and Loan Analysis](Images/Borrower_And_Loan_Analysis.png)

 

---

 

## 📄 Page 3 — Credit Risk Drivers

 

### Purpose

 

Focuses on the major variables associated with default risk.

 

### Includes

 

- Default Rate by Credit Score

- Default Rate by Credit Utilization

- Default Rate by Delinquencies

- Default Rate by Interest Rate

- Default Rate by Risk Grade

 

### Screenshot

 

![Credit Risk Drivers](Images/Credit_Risk_Drivers.png)

 

---

 

## 📄 Page 4 — Risk Scoring & High-Risk Loans

 

### Purpose

 

Provides a practical risk-monitoring view.

 

### Includes

 

- Risk Category Distribution

- Default Rate by Risk Category

- Average Risk Score

- High-Risk Loan Count

- High-Risk Loan Amount

- High-Risk Loan Table

- State filter

- Loan Purpose filter

- Risk Grade filter

 

### Screenshot

 

![Risk Scoring and High-Risk Loans](Images/Risk_Scoring_And_High_Risk_Loans.png)

 

---

 

# 💡 Key Business Insights

 

### 1. Credit Utilization Is an Important Risk Indicator

 

Default rates increased from **6.58%** for Low utilization to **14.87%** for Very High utilization.

 

### 2. Delinquency History Is Associated With Higher Default Risk

 

Default rates increased from **7.94%** for zero delinquencies to **23.81%** for three delinquencies.

 

### 3. Credit Score Is an Important Predictive Feature

 

Credit score was among the strongest variables identified by Random Forest.

 

### 4. Interest Rate Is Associated With Default

 

Interest rate had the strongest positive numerical correlation with default among the analyzed numerical variables.

 

### 5. Risk Scoring Can Prioritize Resources

 

The risk-scoring framework separates the portfolio into Low, Medium, and High Risk categories, helping credit teams prioritize additional review.

 

### 6. The Model Is a Decision-Support Tool

 

ROC-AUC of **0.6403** indicates moderate predictive discrimination. The model should therefore support, rather than replace, credit-risk judgment.

 

---

 

# 📌 Business Recommendations

 

### Risk Monitoring

Prioritize High Risk loans for additional review and monitoring.

 

### Credit Utilization

Treat high credit utilization as an additional warning indicator.

 

### Delinquency History

Use previous delinquency behavior as an important risk indicator.

 

### Risk-Based Decision Making

Use model-generated risk scores to support differentiated review strategies.

 

### Continuous Model Monitoring

Retrain and validate the model periodically using new loan-performance data.

 

---

 

# ⚠️ Limitations

 

The final model achieved ROC-AUC of **0.6403**, indicating moderate predictive ability.

 

The model should not be used as the sole basis for automated lending decisions.

 

Potential improvements:

 

- Hyperparameter tuning

- Additional feature engineering

- Probability calibration

- XGBoost / LightGBM

- Cross-validation

- Cost-sensitive learning

- More historical borrower information

- Time-based validation

- External validation

- Model monitoring

- SHAP explainability

- API deployment

 

---

 

# 📂 Project Structure

 

```text

Credit-risk/

│

├── README.md

│

├── Python/

│   ├── 01_load_and_inspect.py

│   ├── 02_Data_Cleaning.py

│   ├── 03_EDA.py

│   ├── 04_model_preparation.py

│   ├── 05_random_forest.py

│   ├── 06_evaluation_model.py

│   ├── 07_feature_importance.py

│   ├── 08_logistic_regression.py

│   ├── 09_logistic_regression_scaled.py

│   ├── 10_threshold_analysis.py

│   ├── 11_model_comparison.py

│   ├── 12_final_model_visuals.py

│   └── 13_risk_scoring.py

│

├── SQL/

│   ├── 01_Data_Import_Validation.sql

│   ├── 02_Business_Analysis.sql

│   ├── 03_Risk_Analysis.sql

│   ├── 04_Data_Quality_Analysis.sql

│   └── 04B_ML_Dataset_Preparation.sql

│

├── Reports/

│   ├── correlation_with_default.png

│   ├── default_rate_credit_score.png

│   ├── default_rate_delinquency.png

│   ├── default_rate_utilization.png

│   ├── feature_importance.xlsx

│   ├── final_confusion_matrix.png

│   ├── final_precision_recall_curve.png

│   ├── final_roc_curve.png

│   ├── loan_risk_scores.xlsx

│   ├── logistic_regression_results.xlsx

│   ├── model_comparison.xlsx

│   ├── risk_category_summary.xlsx

│   ├── scaled_logistic_results.xlsx

│   └── threshold_analysis.xlsx

│

├── Images/

│   ├── Credit_Risk_Overview.png

│   ├── Borrower_And_Loan_Analysis.png

│   ├── Credit_Risk_Drivers.png

│   └── Risk_Scoring_And_High_Risk_Loans.png

│

├── Power BI Dashboards/

│   └── Credit_Risk_Dashboard.pbix

│

└── data/

    └── README.md

```

 

---

 

# 🐍 Python Scripts

 

| Script | Purpose |

|---|---|

| `01_load_and_inspect.py` | Load and inspect the dataset |

| `02_Data_Cleaning.py` | Clean and validate the dataset |

| `03_EDA.py` | Exploratory data analysis |

| `04_model_preparation.py` | Prepare training/testing data |

| `05_random_forest.py` | Train Random Forest |

| `06_evaluation_model.py` | Evaluate Random Forest |

| `07_feature_importance.py` | Generate feature importance |

| `08_logistic_regression.py` | Train Logistic Regression |

| `09_logistic_regression_scaled.py` | Train Scaled Logistic Regression |

| `10_threshold_analysis.py` | Analyze thresholds |

| `11_model_comparison.py` | Compare models |

| `12_final_model_visuals.py` | Generate model visualizations |

| `13_risk_scoring.py` | Generate loan-level risk scores |

 

---

 

# 🗄️ SQL Scripts

 

| Script | Purpose |

|---|---|

| `01_Data_Import_Validation.sql` | Data import and validation |

| `02_Business_Analysis.sql` | Business analysis |

| `03_Risk_Analysis.sql` | Risk analysis |

| `04_Data_Quality_Analysis.sql` | Data-quality analysis |

| `04B_ML_Dataset_Preparation.sql` | ML dataset preparation |

 

---

 

# 📊 Reports

 

### EDA

 

```text

correlation_with_default.png

default_rate_credit_score.png

default_rate_delinquency.png

default_rate_utilization.png

```

 

### Model Outputs

 

```text

feature_importance.xlsx

logistic_regression_results.xlsx

scaled_logistic_results.xlsx

model_comparison.xlsx

threshold_analysis.xlsx

```

 

### Risk Outputs

 

```text

loan_risk_scores.xlsx

risk_category_summary.xlsx

```

 

### Model Visualizations

 

```text

final_confusion_matrix.png

final_roc_curve.png

final_precision_recall_curve.png

```

 

---

 

# 🚀 How to Run

 

## 1. Clone

 

```bash

git clone <your-repository-url>

cd Credit-risk

```

 

## 2. Install Dependencies

 

```bash

pip install pandas numpy scikit-learn matplotlib joblib

```

 

## 3. Add Dataset

 

```text

data/ml_loan_dataset.csv

```

 

> The raw dataset should generally not be uploaded to a public repository if it contains sensitive or restricted information.

 

## 4. Run Scripts

 

```bash

python Python/01_load_and_inspect.py

python Python/02_Data_Cleaning.py

python Python/03_EDA.py

python Python/04_model_preparation.py

python Python/05_random_forest.py

python Python/06_evaluation_model.py

python Python/07_feature_importance.py

python Python/08_logistic_regression.py

python Python/09_logistic_regression_scaled.py

python Python/10_threshold_analysis.py

python Python/11_model_comparison.py

python Python/12_final_model_visuals.py

python Python/13_risk_scoring.py

```

 

## 5. Open Power BI

 

```text

Power BI Dashboards/Credit_Risk_Dashboard.pbix

```

 

Refresh the generated risk-scoring data in Power BI.

 

---

 

# 🔐 Data Privacy

 

Do not publish customer-level or sensitive data without authorization.

 

Recommended `.gitignore`:

 

```gitignore

data/*.csv

Reports/*.csv

*.pkl

*.joblib

__pycache__/

*.pyc

.vscode/

```

 

---

 

# 📈 Future Improvements

 

- XGBoost

- LightGBM

- Hyperparameter optimization

- SHAP explainability

- Probability calibration

- Cross-validation

- Cost-sensitive learning

- Advanced feature engineering

- Time-based validation

- Model drift detection

- Automated risk alerts

- REST API

- Real-time risk scoring

- Model monitoring

 

---

 

# 🏁 Conclusion

 

This project demonstrates a complete end-to-end credit-risk analytics workflow:

 

**MySQL + Python + Machine Learning + Risk Scoring + Power BI**

 

The final solution transforms raw loan data into:

 

- Clean analytical data

- Business insights

- Machine-learning predictions

- Default probabilities

- 0–100 risk scores

- Low / Medium / High Risk categories

- Interactive Power BI dashboards

 

The **Scaled Logistic Regression** model was selected as the leading model based on ROC-AUC, recall, and F1 performance.

 

The Power BI dashboard provides both portfolio-level monitoring and detailed risk analysis.

 

---

 

# ⭐ Final Results

 

| Metric | Result |

|---|---:|

| Total Loans | **80,000** |

| Total Defaults | **6,900** |

| Non-Defaults | **73,100** |

| Default Rate | **8.63%** |

| Invalid Credit Scores | **1,311** |

| Zero-Income Records | **613** |

| Median Credit Score | **738** |

| Training Records | **64,000** |

| Testing Records | **16,000** |

| Best Model | **Scaled Logistic Regression** |

| ROC-AUC | **0.6403** |

| Recall | **59.20%** |

| F1 Score | **20.80%** |

| High-Risk Loans | **8,000** |

| High-Risk Portfolio Share | **10%** |

 

---

 

# 👨‍💻 Author

 

## Syed Mohammed Saad

 

**Credit Risk & Loan Default Prediction**

 

**MySQL • Python • Pandas • NumPy • Scikit-learn • Matplotlib • Power BI • VS Code**

 

If you found this project useful or have suggestions for improvement, feel free to connect with me on GitHub or LinkedIn.