#inner join
SELECT
    t.tran_id,
    t.customer_id,
    c.customer_name,
    c.city,
    t.amount,
    t.status
FROM transactions t
INNER JOIN customers c
    ON t.customer_id = c.customer_id;

#left 

SELECT
    t.tran_id,
    t.customer_id,
    c.customer_name,
    c.city,
    t.amount,
    t.status
FROM transactions t
LEFT JOIN customers c
    ON t.customer_id = c.customer_id;

#right 
SELECT
    t.tran_id,
    c.customer_id,
    c.customer_name,
    c.city,
    t.amount
FROM transactions t
RIGHT JOIN customers c
    ON t.customer_id = c.customer_id;

#full outer
SELECT
    t.tran_id,
    t.customer_id AS transaction_customer_id,
    c.customer_id AS master_customer_id,
    c.customer_name,
    c.city,
    t.amount,
    t.status
FROM transactions t
FULL OUTER JOIN customers c
    ON t.customer_id = c.customer_id;