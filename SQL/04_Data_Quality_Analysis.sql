-- Check missing values: customers

USE credit_risk_db;

SELECT
    COUNT(*) AS total_rows,
    SUM(customer_id IS NULL) AS missing_customer_id,
    SUM(age IS NULL) AS missing_age,
    SUM(gender IS NULL) AS missing_gender,
    SUM(employment_type IS NULL) AS missing_employment_type,
    SUM(employment_length_years IS NULL) AS missing_employment_length,
    SUM(annual_income_inr IS NULL) AS missing_income,
    SUM(education_level IS NULL) AS missing_education,
    SUM(city IS NULL) AS missing_city,
    SUM(state IS NULL) AS missing_state,
    SUM(customer_since IS NULL) AS missing_customer_since
FROM customers;

-- Check missing values: credit_profiles

SELECT
    COUNT(*) AS total_rows,
    SUM(customer_id IS NULL) AS missing_customer_id,
    SUM(credit_score IS NULL) AS missing_credit_score,
    SUM(credit_utilization IS NULL) AS missing_credit_utilization,
    SUM(num_delinquencies IS NULL) AS missing_delinquencies
FROM credit_profiles;

-- Check missing values: loan_applications

SELECT
    COUNT(*) AS total_rows,
    SUM(application_id IS NULL) AS missing_application_id,
    SUM(customer_id IS NULL) AS missing_customer_id,
    SUM(application_date IS NULL) AS missing_application_date,
    SUM(application_status IS NULL) AS missing_application_status,
    SUM(loan_purpose IS NULL) AS missing_loan_purpose,
    SUM(requested_amount_inr IS NULL) AS missing_requested_amount
FROM loan_applications;

-- Check missing values: loans

SELECT
    COUNT(*) AS total_rows,
    SUM(loan_id IS NULL) AS missing_loan_id,
    SUM(customer_id IS NULL) AS missing_customer_id,
    SUM(application_id IS NULL) AS missing_application_id,
    SUM(loan_date IS NULL) AS missing_loan_date,
    SUM(loan_amount_inr IS NULL) AS missing_loan_amount,
    SUM(loan_term_months IS NULL) AS missing_loan_term,
    SUM(interest_rate_pct IS NULL) AS missing_interest_rate,
    SUM(loan_purpose IS NULL) AS missing_loan_purpose,
    SUM(approval_status IS NULL) AS missing_approval_status,
    SUM(loan_status IS NULL) AS missing_loan_status,
    SUM(risk_grade IS NULL) AS missing_risk_grade
FROM loans;

-- Check missing values: loan_outcomes

SELECT
    COUNT(*) AS total_rows,
    SUM(loan_id IS NULL) AS missing_loan_id,
    SUM(default_flag IS NULL) AS missing_default_flag,
    SUM(exposure_at_default_inr IS NULL) AS missing_exposure,
    SUM(recovery_amount_inr IS NULL) AS missing_recovery,
    SUM(loss_amount_inr IS NULL) AS missing_loss
FROM loan_outcomes;

-- Check missing values: payments

SELECT
    COUNT(*) AS total_rows,
    SUM(payment_id IS NULL) AS missing_payment_id,
    SUM(loan_id IS NULL) AS missing_loan_id,
    SUM(payment_due_date IS NULL) AS missing_payment_due_date,
    SUM(payment_date IS NULL) AS missing_payment_date,
    SUM(due_amount_inr IS NULL) AS missing_due_amount,
    SUM(paid_amount_inr IS NULL) AS missing_paid_amount,
    SUM(days_past_due IS NULL) AS missing_days_past_due,
    SUM(payment_status IS NULL) AS missing_payment_status,
    SUM(remaining_balance_inr IS NULL) AS missing_remaining_balance
FROM payments;

-- Check duplicate customer IDs

SELECT
    customer_id,
    COUNT(*) AS duplicate_count
FROM customers
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

-- Check duplicate customer IDs in credit_profiles

SELECT
    customer_id,
    COUNT(*) AS duplicate_count
FROM credit_profiles
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

-- Check duplicate application IDs

SELECT
    application_id,
    COUNT(*) AS duplicate_count
FROM loan_applications
GROUP BY application_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

-- Check duplicate loan IDs

SELECT
    loan_id,
    COUNT(*) AS duplicate_count
FROM loans
GROUP BY loan_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

-- Check duplicate loan IDs in loan_outcomes

SELECT
    loan_id,
    COUNT(*) AS duplicate_count
FROM loan_outcomes
GROUP BY loan_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

-- Check duplicate payment IDs

SELECT
    payment_id,
    COUNT(*) AS duplicate_count
FROM payments
GROUP BY payment_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

-- Check invalid customer ages

SELECT
    MIN(age) AS minimum_age,
    MAX(age) AS maximum_age,
    COUNT(*) AS invalid_age_records
FROM customers
WHERE age < 18
   OR age > 100;
   
-- Check customer age range

SELECT
    MIN(age) AS minimum_age,
    MAX(age) AS maximum_age,
    AVG(age) AS average_age
FROM customers;

-- Check invalid annual income

SELECT
    MIN(annual_income_inr) AS minimum_income,
    MAX(annual_income_inr) AS maximum_income,
    ROUND(AVG(annual_income_inr), 2) AS average_income,
    SUM(annual_income_inr <= 0) AS invalid_income_records
FROM customers;

-- Investigate invalid income records

SELECT
    employment_type,
    COUNT(*) AS customers,
    MIN(annual_income_inr) AS minimum_income,
    MAX(annual_income_inr) AS maximum_income
FROM customers
WHERE annual_income_inr <= 0
GROUP BY employment_type
ORDER BY customers DESC;

-- Default rate for zero-income customers

SELECT
    CASE
        WHEN c.annual_income_inr = 0 THEN 'Zero Income'
        ELSE 'Positive Income'
    END AS income_status,
    COUNT(DISTINCT c.customer_id) AS customers,
    COUNT(DISTINCT CASE
        WHEN o.default_flag = 1 THEN c.customer_id
    END) AS defaulted_customers,
    ROUND(
        100 * COUNT(DISTINCT CASE
            WHEN o.default_flag = 1 THEN c.customer_id
        END) / COUNT(DISTINCT c.customer_id),
        2
    ) AS default_rate
FROM customers c
JOIN loans l
    ON c.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY income_status;

-- Check credit score range

SELECT
    MIN(credit_score) AS minimum_credit_score,
    MAX(credit_score) AS maximum_credit_score,
    ROUND(AVG(credit_score), 2) AS average_credit_score,
    SUM(credit_score < 300 OR credit_score > 850) AS invalid_credit_scores
FROM credit_profiles;

-- Investigate invalid credit scores

SELECT
    credit_score,
    COUNT(*) AS customer_count
FROM credit_profiles
WHERE credit_score < 300
   OR credit_score > 850
GROUP BY credit_score
ORDER BY credit_score;

-- Summarize invalid credit scores

SELECT
    CASE
        WHEN credit_score = 0 THEN 'Score 0'
        WHEN credit_score > 850 THEN 'Above 850'
        ELSE 'Other Invalid'
    END AS invalid_score_type,
    COUNT(*) AS customer_count
FROM credit_profiles
WHERE credit_score < 300
   OR credit_score > 850
GROUP BY invalid_score_type
ORDER BY customer_count DESC;

-- Check credit utilization range

SELECT
    MIN(credit_utilization) AS minimum_utilization,
    MAX(credit_utilization) AS maximum_utilization,
    ROUND(AVG(credit_utilization), 4) AS average_utilization,
    SUM(
        credit_utilization < 0
        OR credit_utilization > 1
    ) AS invalid_utilization_records
FROM credit_profiles;

-- Check loan amount validity

SELECT
    MIN(loan_amount_inr) AS minimum_loan_amount,
    MAX(loan_amount_inr) AS maximum_loan_amount,
    ROUND(AVG(loan_amount_inr), 2) AS average_loan_amount,
    SUM(loan_amount_inr <= 0) AS invalid_loan_amounts
FROM loans;

-- Check interest rate validity

SELECT
    MIN(interest_rate_pct) AS minimum_interest_rate,
    MAX(interest_rate_pct) AS maximum_interest_rate,
    ROUND(AVG(interest_rate_pct), 2) AS average_interest_rate,
    SUM(interest_rate_pct <= 0) AS invalid_interest_rates
FROM loans;

-- Validate loan outcome amounts

SELECT
    MIN(exposure_at_default_inr) AS minimum_exposure,
    MIN(recovery_amount_inr) AS minimum_recovery,
    MIN(loss_amount_inr) AS minimum_loss,
    MAX(exposure_at_default_inr) AS maximum_exposure,
    MAX(recovery_amount_inr) AS maximum_recovery,
    MAX(loss_amount_inr) AS maximum_loss
FROM loan_outcomes;

-- Validate loss calculation

SELECT
    COUNT(*) AS inconsistent_records
FROM loan_outcomes
WHERE ROUND(loss_amount_inr, 2)
      <> ROUND(exposure_at_default_inr - recovery_amount_inr, 2);
      
	-- Investigate loss calculation differences

SELECT
    COUNT(*) AS inconsistent_records,
    ROUND(
        MIN(
            loss_amount_inr
            - (exposure_at_default_inr - recovery_amount_inr)
        ), 2
    ) AS minimum_difference,
    ROUND(
        MAX(
            loss_amount_inr
            - (exposure_at_default_inr - recovery_amount_inr)
        ), 2
    ) AS maximum_difference,
    ROUND(
        AVG(
            loss_amount_inr
            - (exposure_at_default_inr - recovery_amount_inr)
        ), 2
    ) AS average_difference
FROM loan_outcomes
WHERE ROUND(loss_amount_inr, 2)
      <> ROUND(exposure_at_default_inr - recovery_amount_inr, 2);
      
-- Validate recovery against exposure

SELECT
    COUNT(*) AS invalid_recovery_records
FROM loan_outcomes
WHERE recovery_amount_inr > exposure_at_default_inr;

-- Check negative loan outcome values

SELECT
    SUM(exposure_at_default_inr < 0) AS negative_exposure,
    SUM(recovery_amount_inr < 0) AS negative_recovery,
    SUM(loss_amount_inr < 0) AS negative_loss
FROM loan_outcomes;

-- Check negative payment values

SELECT
    SUM(due_amount_inr < 0) AS negative_due_amount,
    SUM(paid_amount_inr < 0) AS negative_paid_amount,
    SUM(remaining_balance_inr < 0) AS negative_remaining_balance
FROM payments;

-- Validate payment status values

SELECT
    payment_status,
    COUNT(*) AS total_payments
FROM payments
GROUP BY payment_status
ORDER BY total_payments DESC;

-- Validate days past due

SELECT
    MIN(days_past_due) AS minimum_dpd,
    MAX(days_past_due) AS maximum_dpd,
    ROUND(AVG(days_past_due), 2) AS average_dpd,
    SUM(days_past_due < 0) AS negative_dpd_records
FROM payments;

-- Validate loan status values

SELECT
    loan_status,
    COUNT(*) AS total_loans
FROM loans
GROUP BY loan_status
ORDER BY total_loans DESC;

-- Validate approval status values

SELECT
    approval_status,
    COUNT(*) AS total_loans
FROM loans
GROUP BY approval_status
ORDER BY total_loans DESC;

-- Check loans with missing application references

SELECT
    COUNT(*) AS loans_without_application
FROM loans l
LEFT JOIN loan_applications a
    ON l.application_id = a.application_id
WHERE a.application_id IS NULL;

-- Check loans with missing customer references

SELECT
    COUNT(*) AS loans_without_customer
FROM loans l
LEFT JOIN customers c
    ON l.customer_id = c.customer_id
WHERE c.customer_id IS NULL;

-- Check loan outcomes with missing loan references

SELECT
    COUNT(*) AS outcomes_without_loan
FROM loan_outcomes o
LEFT JOIN loans l
    ON o.loan_id = l.loan_id
WHERE l.loan_id IS NULL;

-- Check payments with missing loan references

SELECT
    COUNT(*) AS payments_without_loan
FROM payments p
LEFT JOIN loans l
    ON p.loan_id = l.loan_id
WHERE l.loan_id IS NULL;