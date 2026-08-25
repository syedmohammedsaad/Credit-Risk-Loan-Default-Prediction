-- Check ML target distribution

USE credit_risk_db;

SELECT
    default_flag,
    COUNT(*) AS total_loans,
    ROUND(100 * COUNT(*) / (SELECT COUNT(*) FROM loan_outcomes), 2) AS percentage
FROM loan_outcomes
GROUP BY default_flag
ORDER BY default_flag;

-- Create ML feature dataset

USE credit_risk_db;

CREATE OR REPLACE VIEW ml_loan_dataset AS

SELECT
    l.loan_id,
    l.customer_id,

    -- Customer features
    c.age,
    c.gender,
    c.employment_type,
    c.employment_length_years,
    c.annual_income_inr,
    c.education_level,
    c.state,

    -- Credit features
    cp.credit_score,
    cp.credit_utilization,
    cp.num_delinquencies,

    -- Loan features
    l.loan_amount_inr,
    l.loan_term_months,
    l.interest_rate_pct,
    l.loan_purpose,
    l.risk_grade,

    -- Target
    o.default_flag

FROM loans l

JOIN customers c
    ON l.customer_id = c.customer_id

JOIN credit_profiles cp
    ON l.customer_id = cp.customer_id

JOIN loan_outcomes o
    ON l.loan_id = o.loan_id;
    
-- Verify ML dataset

SELECT
    COUNT(*) AS total_ml_records,
    SUM(default_flag = 1) AS default_records,
    SUM(default_flag = 0) AS non_default_records
FROM ml_loan_dataset;

-- Inspect ML dataset structure

DESCRIBE ml_loan_dataset;

-- Check ML dataset data-quality flags

SELECT
    SUM(annual_income_inr = 0) AS zero_income_records,
    SUM(credit_score < 300 OR credit_score > 850) AS invalid_credit_score_records
FROM ml_loan_dataset;

-- Final ML dataset summary

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(DISTINCT loan_id) AS unique_loans,
    SUM(default_flag = 1) AS default_records,
    ROUND(100 * AVG(default_flag), 2) AS default_rate
FROM ml_loan_dataset;

-- Verify the ML view again
USE credit_risk_db;
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT loan_id) AS unique_loans,
    SUM(default_flag = 1) AS defaults,
    ROUND(100 * AVG(default_flag), 2) AS default_rate
FROM ml_loan_dataset;

-- Export ML dataset
USE credit_risk_db;


-- Check where MySQL allows file exports

SHOW VARIABLES LIKE 'secure_file_priv';

-- Export complete ML dataset

SELECT *
FROM ml_loan_dataset
INTO OUTFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/ml_loan_dataset.csv'
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n';