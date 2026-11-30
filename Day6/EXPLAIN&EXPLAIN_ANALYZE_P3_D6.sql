#EXPLAIN shows the execution plan PostgreSQL intends to use.

EXPLAIN
SELECT *
FROM payment_logs
WHERE tran_id = 'TXN987654';

Index Scan using idx_unique_tran_id on payment_logs  (cost=0.42..8.44 rows=1 width=34)
Index Cond: (tran_id = 'TXN987654'::text)

Term	                Meaning
Index Scan	    Uses an index to find rows
Seq Scan	    Scans the table sequentially
cost	        Planner's estimated relative cost
rows	        Estimated number of output rows
width	        Estimated average row width in bytes
Index Cond	    Condition applied through the index


#EXPLAIN ANALYZE actually executes the query and reports measured execution information.

EXPLAIN ANALYZE
SELECT *
FROM payment_logs
WHERE tran_id = 'TXN987654';

"Index Scan using idx_unique_tran_id on payment_logs  (cost=0.42..8.44 rows=1 width=34) (actual time=0.112..0.115 rows=1.00 loops=1)"
"  Index Cond: (tran_id = 'TXN987654'::text)"
"  Index Searches: 1"
"  Buffers: shared hit=4"
"Planning Time: 0.345 ms"
"Execution Time: 0.181 ms"

Metric	                        Meaning
actual  time	    Measured execution time in milliseconds
actual  rows	    Actual number of rows returned by the node
loops	            Number of times the plan node executed
estimated rows	    Planner's estimated number of rows

befor indexing 

"Gather  (cost=1000.00..14592.43 rows=1 width=34) (actual time=237.071..454.081 rows=1.00 loops=1)"
"  Workers Planned: 2"
"  Workers Launched: 2"
"  Buffers: shared hit=3548 read=4836"
"  ->  Parallel Seq Scan on payment_logs  (cost=0.00..13592.33 rows=1 width=34) (actual time=78.726..80.096 rows=0.33 loops=3)"
"        Filter: (tran_id = 'TXN987654'::text)"
"        Rows Removed by Filter: 333333"
"        Buffers: shared hit=3548 read=4836"
"Planning Time: 0.105 ms"
"Execution Time: 454.123 ms"