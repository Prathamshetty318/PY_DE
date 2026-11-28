WITH successful_transactions AS (
    SELECT *
    FROM transactions
    WHERE status = 'SUCCESS'
)
SELECT *
FROM successful_transactions;

------------------------------------------------------------------------------------------------

with successful_transactions as(
	select * from transactions
	where status = 'SUCCESS'
),

customer_totals as(
	select 
	customer_id,
	count(*) as transaction_count,
	sum(amount) as total_amount
	from successful_transactions
	group by customer_id
)

select * from customer_totals
where total_amount > 5000;

------------------------------------------------------------------------------------------------------------------
without cte subquery 

select count(*),customer_id,sum(amount) as total_amount
from (select * from transactions where status = 'SUCCESS')
as successful_transaction
group by customer_id


with cte 

WITH successful_transactions AS (
    SELECT *
    FROM transactions
    WHERE status = 'SUCCESS'
)
SELECT
    customer_id,
    SUM(amount)
FROM successful_transactions
GROUP BY customer_id;