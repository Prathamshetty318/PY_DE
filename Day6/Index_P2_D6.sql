create Index idx_payment_logs_tran_id
on payment_logs(tran_id);

#Without index 
Seq Scan on payment_logs
  Filter: (tran_id = 'TXN987654')

#With Index
Index Scan using idx_payment_logs_tran_id
  on payment_logs



# What is selectivity?

Selectivity describes how effectively a filter narrows down the rows.

Filter	Rows returned	Selectivity intuition
tran_id = one ID	1	Very selective
customer_id = C101	100	Selective
status = SUCCESS	700,000	Low selectivity
amount > 0	990,000	Very low selectivity

so a tran_id is better for index where a full table scan is better for success case

#Types of indexes

B-tree - common and default

Good for:
- Equality searches =
- Range searches >, <, BETWEEN
- Sorting
- Some prefix-pattern searches

Composite index

An index containing more than one column.

CREATE INDEX idx_payment_logs_status_created
ON payment_logs(status, created_at);

Composite index order example

CREATE INDEX idx_customer_status
ON transactions(customer_id, status);

useful when search using customer_id but not when status while serching using one condition

Unique indexes

A unique index prevents duplicate values.

CREATE UNIQUE INDEX idx_unique_tran_id
ON payment_logs(tran_id);