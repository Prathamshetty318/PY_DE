SELECT
    tran_id,
    customer_id,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id
    ) AS customer_total
FROM transactions;

select *,row_number over (order by customer_id desc) from transactions 

#PARTITION BY

SELECT
    tran_id,
    customer_id,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id
    ) AS customer_total
FROM transactions;

#ROW_NUMBER()

SELECT
    tran_id,
    customer_id,
    amount,
    ROW_NUMBER() OVER (
        PARTITION BY customer_id
        ORDER BY amount DESC
    ) AS row_num
FROM transactions;

#Running total

SELECT
    tran_id,
    customer_id,
    amount,
    SUM(amount) OVER (
        ORDER BY tran_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total
FROM transactions;

#ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW

means:
Start at the first row in the ordered window.
Include every row up to the current row.
Calculate the sum.

Moving average
#ROWS BETWEEN 2 PRECEDING AND CURRENT ROW

Current transaction
Previous transaction
Transaction before that

#LAG - previous data
#LEAD - next a,mount