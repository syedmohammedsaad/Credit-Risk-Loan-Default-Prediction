-- Portfolio overview

USE credit_risk_db;

SELECT
    COUNT(*) AS total_loans,
    SUM(loan_amount_inr) AS total_loan_amount,
    ROUND(AVG(loan_amount_inr), 2) AS average_loan_amount,
    ROUND(AVG(interest_rate_pct), 2) AS average_interest_rate
FROM loans;

-- Approval vs rejection

SELECT
    application_status,
    COUNT(*) AS total_applications,
    ROUND(
        100 * COUNT(*) / (SELECT COUNT(*) FROM loan_applications),
        2
    ) AS percentage
FROM loan_applications
GROUP BY application_status;

-- Default rate

SELECT
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(100 * AVG(default_flag), 2) AS default_rate
FROM loan_outcomes;

-- Default rate by loan purpose

SELECT
    l.loan_purpose,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM loans l
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY l.loan_purpose
ORDER BY default_rate DESC;

-- Default rate by credit score

SELECT
    CASE
        WHEN cp.credit_score < 580 THEN 'Below 580'
        WHEN cp.credit_score < 650 THEN '580-649'
        WHEN cp.credit_score < 700 THEN '650-699'
        WHEN cp.credit_score < 750 THEN '700-749'
        WHEN cp.credit_score < 800 THEN '750-799'
        ELSE '800+'
    END AS credit_score_band,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM loans l
JOIN credit_profiles cp
    ON l.customer_id = cp.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY credit_score_band
ORDER BY default_rate DESC;

-- Default rate by employment type

SELECT
    c.employment_type,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM customers c
JOIN loans l
    ON c.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY c.employment_type
ORDER BY default_rate DESC;

-- Default rate by state

SELECT
    c.state,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM customers c
JOIN loans l
    ON c.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY c.state
ORDER BY default_rate DESC;

-- Loan portfolio by purpose

SELECT
    loan_purpose,
    COUNT(*) AS total_loans,
    SUM(loan_amount_inr) AS total_loan_amount,
    ROUND(AVG(loan_amount_inr), 2) AS average_loan_amount
FROM loans
GROUP BY loan_purpose
ORDER BY total_loan_amount DESC;

-- Default exposure and loss by loan purpose

SELECT
    l.loan_purpose,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate,
    SUM(o.exposure_at_default_inr) AS default_exposure,
    SUM(o.loss_amount_inr) AS total_loss
FROM loans l
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY l.loan_purpose
ORDER BY total_loss DESC;

-- Loss rate by loan purpose

SELECT
    l.loan_purpose,
    SUM(l.loan_amount_inr) AS total_loan_amount,
    SUM(o.loss_amount_inr) AS total_loss,
    ROUND(
        100 * SUM(o.loss_amount_inr) / SUM(l.loan_amount_inr),
        2
    ) AS loss_rate
FROM loans l
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY l.loan_purpose
ORDER BY loss_rate DESC;

-- Default rate by income band

SELECT
    CASE
        WHEN c.annual_income_inr < 300000 THEN 'Below 3L'
        WHEN c.annual_income_inr < 500000 THEN '3L-5L'
        WHEN c.annual_income_inr < 750000 THEN '5L-7.5L'
        WHEN c.annual_income_inr < 1000000 THEN '7.5L-10L'
        ELSE '10L+'
    END AS income_band,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM customers c
JOIN loans l
    ON c.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY income_band
ORDER BY default_rate DESC;

-- Default rate by credit utilization

SELECT
    CASE
        WHEN cp.credit_utilization < 0.30 THEN 'Below 30%'
        WHEN cp.credit_utilization < 0.50 THEN '30%-50%'
        WHEN cp.credit_utilization < 0.70 THEN '50%-70%'
        WHEN cp.credit_utilization < 0.90 THEN '70%-90%'
        ELSE '90%+'
    END AS utilization_band,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY utilization_band
ORDER BY default_rate DESC;

-- Default rate by previous delinquencies

SELECT
    CASE
        WHEN cp.num_delinquencies = 0 THEN 'No Delinquencies'
        WHEN cp.num_delinquencies = 1 THEN '1 Delinquency'
        WHEN cp.num_delinquencies BETWEEN 2 AND 3 THEN '2-3 Delinquencies'
        ELSE '4+ Delinquencies'
    END AS delinquency_band,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY delinquency_band
ORDER BY default_rate DESC;

-- Default rate by risk grade

SELECT
    l.risk_grade,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM loans l
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY l.risk_grade
ORDER BY default_rate DESC;

-- High-risk borrower segment

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
             AND cp.num_delinquencies >= 1
        THEN 'High Risk'
        ELSE 'Other'
    END AS risk_segment,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY risk_segment
ORDER BY default_rate DESC;

-- High-risk exposure

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
             AND cp.num_delinquencies >= 1
        THEN 'High Risk'
        ELSE 'Other'
    END AS risk_segment,
    COUNT(*) AS total_loans,
    SUM(l.loan_amount_inr) AS total_loan_amount,
    SUM(o.loss_amount_inr) AS total_loss,
    ROUND(100 * SUM(o.loss_amount_inr) / SUM(l.loan_amount_inr), 2) AS loss_rate
FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY risk_segment
ORDER BY loss_rate DESC;

-- Payment status analysis

SELECT
    payment_status,
    COUNT(*) AS total_payments,
    ROUND(100 * COUNT(*) / (SELECT COUNT(*) FROM payments), 2) AS percentage
FROM payments
GROUP BY payment_status
ORDER BY total_payments DESC;

-- Days past due analysis

SELECT
    CASE
        WHEN days_past_due = 0 THEN 'On Time'
        WHEN days_past_due BETWEEN 1 AND 30 THEN '1-30 Days'
        WHEN days_past_due BETWEEN 31 AND 60 THEN '31-60 Days'
        WHEN days_past_due BETWEEN 61 AND 90 THEN '61-90 Days'
        ELSE '90+ Days'
    END AS dpd_band,
    COUNT(*) AS total_payments,
    ROUND(100 * COUNT(*) / (SELECT COUNT(*) FROM payments), 2) AS percentage
FROM payments
GROUP BY dpd_band
ORDER BY
    CASE dpd_band
        WHEN 'On Time' THEN 1
        WHEN '1-30 Days' THEN 2
        WHEN '31-60 Days' THEN 3
        WHEN '61-90 Days' THEN 4
        ELSE 5
    END;
    
-- Default rate by payment behavior

SELECT
    CASE
        WHEN p.late_payments > 0 THEN 'Has Late Payment'
        ELSE 'No Late Payments'
    END AS payment_behavior,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM (
    SELECT
        loan_id,
        SUM(CASE WHEN payment_status = 'Late' THEN 1 ELSE 0 END) AS late_payments
    FROM payments
    GROUP BY loan_id
) p
JOIN loan_outcomes o
    ON p.loan_id = o.loan_id
GROUP BY payment_behavior
ORDER BY default_rate DESC;

-- Average days past due by default status

SELECT
    o.default_flag,
    COUNT(DISTINCT p.loan_id) AS total_loans,
    ROUND(AVG(p.days_past_due), 2) AS average_dpd,
    MAX(p.days_past_due) AS maximum_dpd
FROM payments p
JOIN loan_outcomes o
    ON p.loan_id = o.loan_id
GROUP BY o.default_flag;

-- Overall portfolio loss

SELECT
    SUM(exposure_at_default_inr) AS total_default_exposure,
    SUM(recovery_amount_inr) AS total_recovery,
    SUM(loss_amount_inr) AS total_loss,
    ROUND(
        100 * SUM(loss_amount_inr) / SUM(exposure_at_default_inr),
        2
    ) AS loss_rate
FROM loan_outcomes;

-- Recovery rate

SELECT
    SUM(exposure_at_default_inr) AS default_exposure,
    SUM(recovery_amount_inr) AS recovery_amount,
    ROUND(
        100 * SUM(recovery_amount_inr) / SUM(exposure_at_default_inr),
        2
    ) AS recovery_rate
FROM loan_outcomes;

-- Overall portfolio loss rate

SELECT
    SUM(l.loan_amount_inr) AS total_loan_amount,
    SUM(o.loss_amount_inr) AS total_loss,
    ROUND(
        100 * SUM(o.loss_amount_inr) / SUM(l.loan_amount_inr),
        2
    ) AS portfolio_loss_rate
FROM loans l
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id;
    
-- Customer loan concentration

SELECT
    customer_id,
    COUNT(*) AS total_loans,
    SUM(loan_amount_inr) AS total_loan_amount,
    ROUND(AVG(loan_amount_inr), 2) AS average_loan_amount
FROM loans
GROUP BY customer_id
ORDER BY total_loan_amount DESC
LIMIT 10;

-- Customers with multiple loans

SELECT
    COUNT(*) AS customers_with_multiple_loans
FROM (
    SELECT
        customer_id
    FROM loans
    GROUP BY customer_id
    HAVING COUNT(*) > 1
) AS customer_loan_count;

-- Default rate by number of loans

SELECT
    CASE
        WHEN loan_count = 1 THEN '1 Loan'
        WHEN loan_count = 2 THEN '2 Loans'
        WHEN loan_count = 3 THEN '3 Loans'
        ELSE '4+ Loans'
    END AS loan_count_band,
    COUNT(*) AS customers,
    SUM(defaulted) AS defaulted_customers,
    ROUND(100 * AVG(defaulted), 2) AS default_rate
FROM (
    SELECT
        l.customer_id,
        COUNT(DISTINCT l.loan_id) AS loan_count,
        MAX(o.default_flag) AS defaulted
    FROM loans l
    JOIN loan_outcomes o
        ON l.loan_id = o.loan_id
    GROUP BY l.customer_id
) AS customer_summary
GROUP BY loan_count_band
ORDER BY default_rate DESC;

-- Loan exposure by number of loans

SELECT
    CASE
        WHEN loan_count = 1 THEN '1 Loan'
        WHEN loan_count = 2 THEN '2 Loans'
        WHEN loan_count = 3 THEN '3 Loans'
        ELSE '4+ Loans'
    END AS loan_count_band,
    COUNT(*) AS customers,
    ROUND(AVG(total_loan_amount), 2) AS average_customer_exposure,
    ROUND(SUM(total_loan_amount), 2) AS total_exposure
FROM (
    SELECT
        customer_id,
        COUNT(*) AS loan_count,
        SUM(loan_amount_inr) AS total_loan_amount
    FROM loans
    GROUP BY customer_id
) AS customer_summary
GROUP BY loan_count_band
ORDER BY total_exposure DESC;

-- High-exposure defaulted customers

SELECT
    l.customer_id,
    COUNT(*) AS total_loans,
    SUM(l.loan_amount_inr) AS total_loan_amount,
    SUM(o.loss_amount_inr) AS total_loss
FROM loans l
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY l.customer_id
HAVING SUM(l.loan_amount_inr) >= 500000
   AND MAX(o.default_flag) = 1
ORDER BY total_loan_amount DESC
LIMIT 20;

-- Default rate by loan amount

SELECT
    CASE
        WHEN loan_amount_inr < 100000 THEN 'Below 1L'
        WHEN loan_amount_inr < 250000 THEN '1L-2.5L'
        WHEN loan_amount_inr < 500000 THEN '2.5L-5L'
        ELSE '5L+'
    END AS loan_amount_band,
    COUNT(*) AS total_loans,
    SUM(o.default_flag) AS defaulted_loans,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate
FROM loans l
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY loan_amount_band
ORDER BY default_rate DESC;