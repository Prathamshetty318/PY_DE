BEGIN;

SELECT *
FROM accounts
WHERE account_id = 101
FOR UPDATE;

UPDATE accounts
SET balance = balance - 500
WHERE account_id = 101;

COMMIT;

for update is used for lock like util it is commited it is locked to chnage the data from other users 

BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ;

SELECT balance
FROM accounts
WHERE account_id = 101;

-- Other transaction may modify the account.

SELECT balance
FROM accounts
WHERE account_id = 101;

COMMIT;