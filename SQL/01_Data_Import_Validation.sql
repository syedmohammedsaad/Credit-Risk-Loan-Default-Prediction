CREATE DATABASE credit_risk_db;
USE credit_risk_db;

SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS loan_outcomes;
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS loans;
DROP TABLE IF EXISTS loan_applications;
DROP TABLE IF EXISTS credit_profiles;
DROP TABLE IF EXISTS customers;

SET FOREIGN_KEY_CHECKS = 1;

-- ============================================================
-- 1. CUSTOMERS
-- ============================================================

CREATE TABLE customers (
    customer_id VARCHAR(20) NOT NULL,
    age INT,
    gender VARCHAR(20),
    employment_type VARCHAR(50),
    employment_length_years DECIMAL(5,1),
    annual_income_inr DECIMAL(14,2),
    education_level VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(100),
    customer_since DATE,
    PRIMARY KEY (customer_id)
) ENGINE=InnoDB;

-- ============================================================
-- 2. CREDIT PROFILES
-- ============================================================

CREATE TABLE credit_profiles (
    credit_profile_id VARCHAR(20) NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    credit_score INT,
    credit_history_years DECIMAL(5,1),
    num_open_accounts INT,
    num_credit_cards INT,
    total_credit_limit_inr DECIMAL(14,2),
    total_outstanding_debt_inr DECIMAL(14,2),
    credit_utilization DECIMAL(6,3),
    num_delinquencies INT,
    num_previous_defaults INT,
    last_delinquency_days INT,
    PRIMARY KEY (credit_profile_id),
    CONSTRAINT fk_credit_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
) ENGINE=InnoDB;


-- ============================================================
-- 3. LOAN APPLICATIONS
-- ============================================================

CREATE TABLE loan_applications (
    application_id VARCHAR(20) NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    application_date DATE,
    requested_amount_inr DECIMAL(14,2),
    loan_purpose VARCHAR(50),
    application_channel VARCHAR(50),
    requested_term_months INT,
    application_status VARCHAR(20),
    approved_amount_inr DECIMAL(14,2),
    PRIMARY KEY (application_id),
    CONSTRAINT fk_application_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
) ENGINE=InnoDB;

-- ============================================================
-- 4. LOANS
-- ============================================================

CREATE TABLE loans (
    loan_id VARCHAR(20) NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    application_id VARCHAR(20) NOT NULL,
    loan_date DATE,
    loan_amount_inr DECIMAL(14,2),
    loan_term_months INT,
    interest_rate_pct DECIMAL(6,2),
    loan_purpose VARCHAR(50),
    monthly_payment_inr DECIMAL(14,2),
    approval_status VARCHAR(20),
    loan_status VARCHAR(30),
    risk_grade VARCHAR(5),
    PRIMARY KEY (loan_id),
    CONSTRAINT fk_loan_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    CONSTRAINT fk_loan_application
        FOREIGN KEY (application_id) REFERENCES loan_applications(application_id)
) ENGINE=InnoDB;

-- ============================================================
-- 5. PAYMENTS
-- ============================================================

CREATE TABLE payments (
    payment_id VARCHAR(20) NOT NULL,
    loan_id VARCHAR(20) NOT NULL,
    payment_due_date DATE,
    payment_date DATE,
    due_amount_inr DECIMAL(14,2),
    paid_amount_inr DECIMAL(14,2),
    days_past_due INT,
    payment_status VARCHAR(20),
    remaining_balance_inr DECIMAL(14,2),
    PRIMARY KEY (payment_id),
    CONSTRAINT fk_payment_loan
        FOREIGN KEY (loan_id) REFERENCES loans(loan_id)
) ENGINE=InnoDB;

-- ============================================================
-- 6. LOAN OUTCOMES
-- ============================================================

CREATE TABLE loan_outcomes (
    outcome_id VARCHAR(20) NOT NULL,
    loan_id VARCHAR(20) NOT NULL,
    default_flag TINYINT,
    default_date DATE,
    default_reason VARCHAR(50),
    exposure_at_default_inr DECIMAL(14,2),
    recovery_amount_inr DECIMAL(14,2),
    loss_amount_inr DECIMAL(14,2),
    final_status VARCHAR(30),
    PRIMARY KEY (outcome_id),
    UNIQUE KEY uq_outcome_loan (loan_id),
    CONSTRAINT fk_outcome_loan
        FOREIGN KEY (loan_id) REFERENCES loans(loan_id)
) ENGINE=InnoDB;

-- ============================================================
-- INDEXES
-- ============================================================

CREATE INDEX idx_credit_customer
    ON credit_profiles(customer_id);

CREATE INDEX idx_application_customer
    ON loan_applications(customer_id);

CREATE INDEX idx_application_date
    ON loan_applications(application_date);

CREATE INDEX idx_loan_customer
    ON loans(customer_id);

CREATE INDEX idx_loan_date
    ON loans(loan_date);

CREATE INDEX idx_loan_purpose
    ON loans(loan_purpose);

CREATE INDEX idx_payment_loan
    ON payments(loan_id);

CREATE INDEX idx_payment_date
    ON payments(payment_date);

CREATE INDEX idx_payment_dpd
    ON payments(days_past_due);

CREATE INDEX idx_outcome_default
    ON loan_outcomes(default_flag);
    

-- Check local infile setting

SHOW VARIABLES LIKE 'local_infile';

-- Select database

USE credit_risk_db;

-- Enable local file loading

SET GLOBAL local_infile = 1;

-- Check local file loading

SHOW GLOBAL VARIABLES LIKE 'local_infile';


-- Import customers

-- Import customers

USE credit_risk_db;

LOAD DATA LOCAL INFILE
'C:/Users/THIS-PC/Desktop/Credit risk/data/customers.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    customer_id,
    age,
    gender,
    employment_type,
    employment_length_years,
    annual_income_inr,
    education_level,
    city,
    state,
    customer_since
);
-- Check customers

SELECT COUNT(*) AS total_customers
FROM customers;

-- Import credit profiles

LOAD DATA LOCAL INFILE
'C:/Users/THIS-PC/Desktop/Credit risk/data/credit_profiles.csv'
INTO TABLE credit_profiles
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    credit_profile_id,
    customer_id,
    credit_score,
    credit_history_years,
    num_open_accounts,
    num_credit_cards,
    total_credit_limit_inr,
    total_outstanding_debt_inr,
    credit_utilization,
    num_delinquencies,
    num_previous_defaults,
    last_delinquency_days
);

-- Check credit profiles

SELECT COUNT(*) AS total_credit_profiles
FROM credit_profiles;

-- Import loan applications

LOAD DATA LOCAL INFILE
'C:/Users/THIS-PC/Desktop/Credit risk/data/loan_applications.csv'
INTO TABLE loan_applications
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    application_id,
    customer_id,
    application_date,
    requested_amount_inr,
    loan_purpose,
    application_channel,
    requested_term_months,
    application_status,
    approved_amount_inr
);

-- Check loan applications

SELECT COUNT(*) AS total_applications
FROM loan_applications;

-- Import loans

LOAD DATA LOCAL INFILE
'C:/Users/THIS-PC/Desktop/Credit risk/data/loans.csv'
INTO TABLE loans
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    loan_id,
    customer_id,
    application_id,
    loan_date,
    loan_amount_inr,
    loan_term_months,
    interest_rate_pct,
    loan_purpose,
    monthly_payment_inr,
    approval_status,
    loan_status,
    risk_grade
);

-- Check loans

SELECT COUNT(*) AS total_loans
FROM loans;

-- Import payments

LOAD DATA LOCAL INFILE
'C:/Users/THIS-PC/Desktop/Credit risk/data/payments.csv'
INTO TABLE payments
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    payment_id,
    loan_id,
    payment_due_date,
    payment_date,
    due_amount_inr,
    paid_amount_inr,
    days_past_due,
    payment_status,
    remaining_balance_inr
);

-- Check payments

SELECT COUNT(*) AS total_payments
FROM payments;

-- Import loan outcomes

LOAD DATA LOCAL INFILE
'C:/Users/THIS-PC/Desktop/Credit risk/data/loan_outcomes.csv'
INTO TABLE loan_outcomes
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    outcome_id,
    loan_id,
    default_flag,
    default_date,
    default_reason,
    exposure_at_default_inr,
    recovery_amount_inr,
    loss_amount_inr,
    final_status
);

-- Check loan outcomes

SELECT COUNT(*) AS total_outcomes
FROM loan_outcomes;

-- Select database

USE credit_risk_db;
-- Check all tables

SELECT 'customers' AS table_name, COUNT(*) AS row_count
FROM customers

UNION ALL

SELECT 'credit_profiles', COUNT(*)
FROM credit_profiles

UNION ALL

SELECT 'loan_applications', COUNT(*)
FROM loan_applications

UNION ALL

SELECT 'loans', COUNT(*)
FROM loans

UNION ALL

SELECT 'payments', COUNT(*)
FROM payments

UNION ALL

SELECT 'loan_outcomes', COUNT(*)
FROM loan_outcomes;