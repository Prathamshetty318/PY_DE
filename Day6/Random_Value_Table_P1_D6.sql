create table payment_logs as
select 
	generate_series(1,1000000) as id,
	'TXN' || generate_series(1,1000000) as tran_id,
	(random()*10000):: Numeric (12,2) as amount,
	case 
		when random() < 0.7 then 'SUCCESS'
		WHEN random() < 0.5 then 'FAILED'
		ELSE 'PENDING'
	END as status,
	NOW() - random()*interval '365 days' as created_date

select * from payment_logs order by 1 desc

	SELECT *
FROM payment_logs
WHERE tran_id = 'TXN987654';
