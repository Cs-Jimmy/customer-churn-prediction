/* ===============================================================
   Project Title : Telco Customer Churn Analysis
   Dataset       : TelcoCustomerChurn (7043 records)
   Purpose       : Extract business insights using SQL Server
                   window functions for analytical reporting.
   
   Notes:
   - Each query below answers a specific business question.
   - Queries are independent and can be executed separately.
   - Window functions are used instead of simple GROUP BY
     wherever analytical comparison is required.
   =============================================================== */


/* ===============================================================
   1. Rank Customers by Monthly Charges
   ---------------------------------------------------------------
   Business Question:
   Who are the highest-paying customers?

   Insight:
   Helps identify premium customers who contribute the most
   to monthly revenue.
   =============================================================== */

SELECT
    customerID,
    MonthlyCharges,
    RANK() OVER (ORDER BY MonthlyCharges DESC) AS MonthlyChargeRank
FROM TelcoCustomerChurn
ORDER BY MonthlyChargeRank;


/* ===============================================================
   2. Average Monthly Charges by Contract Type
   ---------------------------------------------------------------
   Business Question:
   How does customer spending vary across contract types?

   Insight:
   Compares individual customer charges against the average
   monthly charges of their contract category.
   =============================================================== */

SELECT
    customerID,
    Contract,
    MonthlyCharges,
    AVG(MonthlyCharges) OVER (PARTITION BY Contract)
        AS AvgMonthlyChargesByContract
FROM TelcoCustomerChurn
WHERE Contract IS NOT NULL;


/* ===============================================================
   3. Churn Rate by Payment Method
   ---------------------------------------------------------------
   Business Question:
   Which payment methods are associated with higher churn?

   Insight:
   Calculates churn rate for each payment method using
   window-based aggregation.
   =============================================================== */

SELECT DISTINCT
    PaymentMethod,
    COUNT(*) OVER (PARTITION BY PaymentMethod) AS TotalCustomers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        OVER (PARTITION BY PaymentMethod) AS ChurnedCustomers,
    CAST(
        100.0 *
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
            OVER (PARTITION BY PaymentMethod)
        /
        COUNT(*) OVER (PARTITION BY PaymentMethod)
        AS DECIMAL(5,2)
    ) AS ChurnRatePercent
FROM TelcoCustomerChurn
WHERE PaymentMethod IS NOT NULL;


/* ===============================================================
   4. Running Total of Customer Charges by Tenure
   ---------------------------------------------------------------
   Business Question:
   How does customer value accumulate over time?

   Insight:
   Computes a running total of total charges ordered by tenure,
   showing revenue accumulation as customers stay longer.
   =============================================================== */

SELECT
    customerID,
    tenure,
    TotalCharges,
    SUM(TotalCharges) OVER (
        ORDER BY tenure
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS RunningTotalCharges
FROM TelcoCustomerChurn
WHERE TotalCharges IS NOT NULL
ORDER BY tenure;


/* ===============================================================
   5. Rank Contract Types by Average Churn Rate
   ---------------------------------------------------------------
   Business Question:
   Which contract types are most prone to customer churn?

   Insight:
   Identifies churn risk by contract type and ranks them
   from highest to lowest churn risk.
   =============================================================== */

WITH ContractChurn AS (
    SELECT
        Contract,
        AVG(CASE WHEN Churn = 'Yes' THEN 1.0 ELSE 0.0 END)
            AS AvgChurnRate
    FROM TelcoCustomerChurn
    WHERE Contract IS NOT NULL
    GROUP BY Contract
)
SELECT
    Contract,
    AvgChurnRate,
    DENSE_RANK() OVER (ORDER BY AvgChurnRate DESC)
        AS ChurnRiskRank
FROM ContractChurn;


/* ===============================================================
   6. Compare Individual Monthly Charges to Contract Average
   ---------------------------------------------------------------
   Business Question:
   Which customers are paying above or below their contract
   average?

   Insight:
   Highlights customers whose monthly charges significantly
   differ from the average of their contract group.
   =============================================================== */

SELECT
    customerID,
    Contract,
    MonthlyCharges,
    MonthlyCharges
        - AVG(MonthlyCharges) OVER (PARTITION BY Contract)
        AS ChargeDifferenceFromContractAvg
FROM TelcoCustomerChurn
WHERE Contract IS NOT NULL;
