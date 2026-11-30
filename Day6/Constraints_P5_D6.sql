tran_id VARCHAR(20) PRIMARY KEY -- pk

CREATE TABLE transaction_details (
    tran_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(10),
    amount NUMERIC(12,2),
    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
);  --fk

customer_name VARCHAR(100) NOT NULL -- not null

email VARCHAR(100) UNIQUE --UNIQUE

amount NUMERIC(12,2)
CHECK (amount > 0) --CHECK


#INSERT, UPDATE and DELETE

INSERT INTO transactions
VALUES ('TXN006', 'C101', 2000, 'SUCCESS');

UPDATE transactions
SET status = 'FAILED'
WHERE tran_id = 'TXN006';

DELETE FROM transactions
WHERE tran_id = 'TXN006';

#UPSERT — INSERT or UPDATE

INSERT INTO transactions
    (tran_id, customer_id, amount, status)
VALUES
    ('TXN001', 'C101', 2000, 'SUCCESS')
ON CONFLICT (tran_id)
DO UPDATE SET
    amount = EXCLUDED.amount,
    status = EXCLUDED.status;