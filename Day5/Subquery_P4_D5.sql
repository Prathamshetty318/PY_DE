# subqueries

select avg(amount) from transactions;

select * from transactions where amount >(select avg(amount) from transactions)

#scalar subqueries

SELECT
    tran_id,
    amount
FROM transactions
WHERE amount > 5000;

#IN — matching against multiple values

select * from transactions where customer_id in (Select customer_id from customers where city = 'Mumbai')

#EXISTS — check whether a record exists

SELECT
    c.customer_id,
    c.customer_name
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM transactions t
    WHERE t.customer_id = c.customer_id
);

#NOT EXISTS — find records with no match

SELECT
    c.customer_id,
    c.customer_name
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM transactions t
    WHERE t.customer_id = c.customer_id
);

#Correlated subqueries

SELECT
    t1.tran_id,
    t1.customer_id,
    t1.amount
FROM transactions t1
WHERE t1.amount > (
    SELECT AVG(t2.amount)
    FROM transactions t2
    WHERE t2.customer_id = t1.customer_id
);