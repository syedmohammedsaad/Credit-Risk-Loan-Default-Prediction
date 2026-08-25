-- Risk segment by credit score

USE credit_risk_db;

SELECT
    CASE
        WHEN cp.credit_score < 650 THEN 'High Risk'
        WHEN cp.credit_score < 750 THEN 'Medium Risk'
        ELSE 'Low Risk'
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

-- Risk segment using credit score and utilization

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
        THEN 'High Risk'

        WHEN cp.credit_score < 750
             OR cp.credit_utilization >= 0.50
        THEN 'Medium Risk'

        ELSE 'Low Risk'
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

-- Risk segment using score, utilization and delinquencies

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
             AND cp.num_delinquencies >= 1
        THEN 'High Risk'

        WHEN cp.credit_score < 750
             OR cp.credit_utilization >= 0.50
             OR cp.num_delinquencies >= 1
        THEN 'Medium Risk'

        ELSE 'Low Risk'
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

-- Risk segment exposure

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
             AND cp.num_delinquencies >= 1
        THEN 'High Risk'

        WHEN cp.credit_score < 750
             OR cp.credit_utilization >= 0.50
             OR cp.num_delinquencies >= 1
        THEN 'Medium Risk'

        ELSE 'Low Risk'
    END AS risk_segment,
    COUNT(*) AS total_loans,
    SUM(l.loan_amount_inr) AS total_loan_amount,
    SUM(o.loss_amount_inr) AS total_loss,
    ROUND(
        100 * SUM(o.loss_amount_inr) / SUM(l.loan_amount_inr),
        2
    ) AS loss_rate
FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY risk_segment
ORDER BY loss_rate DESC;

-- Risk segment contribution to total loss

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
             AND cp.num_delinquencies >= 1
        THEN 'High Risk'

        WHEN cp.credit_score < 750
             OR cp.credit_utilization >= 0.50
             OR cp.num_delinquencies >= 1
        THEN 'Medium Risk'

        ELSE 'Low Risk'
    END AS risk_segment,
    SUM(o.loss_amount_inr) AS total_loss,
    ROUND(
        100 * SUM(o.loss_amount_inr) /
        (SELECT SUM(loss_amount_inr) FROM loan_outcomes),
        2
    ) AS loss_contribution_pct
FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY risk_segment
ORDER BY loss_contribution_pct DESC;

-- Expected loss by risk segment

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
             AND cp.num_delinquencies >= 1
        THEN 'High Risk'

        WHEN cp.credit_score < 750
             OR cp.credit_utilization >= 0.50
             OR cp.num_delinquencies >= 1
        THEN 'Medium Risk'

        ELSE 'Low Risk'
    END AS risk_segment,
    COUNT(*) AS total_loans,
    SUM(l.loan_amount_inr) AS total_exposure,
    ROUND(100 * AVG(o.default_flag), 2) AS default_rate,
    ROUND(
        SUM(l.loan_amount_inr) * AVG(o.default_flag),
        2
    ) AS simple_expected_loss
FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id
GROUP BY risk_segment
ORDER BY simple_expected_loss DESC;

-- Calculate LGD

SELECT
    ROUND(
        100 * SUM(loss_amount_inr) /
        SUM(exposure_at_default_inr),
        2
    ) AS portfolio_lgd
FROM loan_outcomes
WHERE default_flag = 1;

-- Calculate loan-level LGD

SELECT
    loan_id,
    exposure_at_default_inr,
    recovery_amount_inr,
    loss_amount_inr,
    ROUND(
        100 * loss_amount_inr / NULLIF(exposure_at_default_inr, 0),
        2
    ) AS lgd_pct
FROM loan_outcomes
WHERE default_flag = 1
ORDER BY lgd_pct DESC
LIMIT 20;

-- LGD by risk segment

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
             AND cp.num_delinquencies >= 1
        THEN 'High Risk'

        WHEN cp.credit_score < 750
             OR cp.credit_utilization >= 0.50
             OR cp.num_delinquencies >= 1
        THEN 'Medium Risk'

        ELSE 'Low Risk'
    END AS risk_segment,

    COUNT(*) AS defaulted_loans,

    SUM(o.exposure_at_default_inr) AS default_exposure,

    SUM(o.loss_amount_inr) AS total_loss,

    ROUND(
        100 * SUM(o.loss_amount_inr) /
        NULLIF(SUM(o.exposure_at_default_inr), 0),
        2
    ) AS lgd_pct

FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id

WHERE o.default_flag = 1

GROUP BY risk_segment
ORDER BY lgd_pct DESC;

-- Expected loss by risk segment

SELECT
    CASE
        WHEN cp.credit_score < 650
             AND cp.credit_utilization >= 0.70
             AND cp.num_delinquencies >= 1
        THEN 'High Risk'

        WHEN cp.credit_score < 750
             OR cp.credit_utilization >= 0.50
             OR cp.num_delinquencies >= 1
        THEN 'Medium Risk'

        ELSE 'Low Risk'
    END AS risk_segment,

    COUNT(*) AS total_loans,

    SUM(l.loan_amount_inr) AS total_exposure,

    ROUND(100 * AVG(o.default_flag), 2) AS pd_pct,

    ROUND(
        100 * SUM(
            CASE
                WHEN o.default_flag = 1
                THEN o.loss_amount_inr
                ELSE 0
            END
        ) /
        NULLIF(
            SUM(
                CASE
                    WHEN o.default_flag = 1
                    THEN o.exposure_at_default_inr
                    ELSE 0
                END
            ), 0
        ),
        2
    ) AS lgd_pct,

    SUM(
        CASE
            WHEN o.default_flag = 1
            THEN o.loss_amount_inr
            ELSE 0
        END
    ) AS observed_loss

FROM credit_profiles cp
JOIN loans l
    ON cp.customer_id = l.customer_id
JOIN loan_outcomes o
    ON l.loan_id = o.loan_id

GROUP BY risk_segment
ORDER BY observed_loss DESC;

-- Expected loss

SELECT
    risk_segment,
    total_loans,
    total_exposure,
    pd_pct,
    lgd_pct,
    ROUND(
        total_exposure
        * (pd_pct / 100)
        * (lgd_pct / 100),
        2
    ) AS expected_loss
FROM (
    SELECT
        CASE
            WHEN cp.credit_score < 650
                 AND cp.credit_utilization >= 0.70
                 AND cp.num_delinquencies >= 1
            THEN 'High Risk'

            WHEN cp.credit_score < 750
                 OR cp.credit_utilization >= 0.50
                 OR cp.num_delinquencies >= 1
            THEN 'Medium Risk'

            ELSE 'Low Risk'
        END AS risk_segment,

        COUNT(*) AS total_loans,

        SUM(l.loan_amount_inr) AS total_exposure,

        100 * AVG(o.default_flag) AS pd_pct,

        100 * SUM(
            CASE
                WHEN o.default_flag = 1
                THEN o.loss_amount_inr
                ELSE 0
            END
        ) / NULLIF(
            SUM(
                CASE
                    WHEN o.default_flag = 1
                    THEN o.exposure_at_default_inr
                    ELSE 0
                END
            ),
            0
        ) AS lgd_pct

    FROM credit_profiles cp
    JOIN loans l
        ON cp.customer_id = l.customer_id
    JOIN loan_outcomes o
        ON l.loan_id = o.loan_id

    GROUP BY risk_segment
) AS risk_summary
ORDER BY expected_loss DESC;