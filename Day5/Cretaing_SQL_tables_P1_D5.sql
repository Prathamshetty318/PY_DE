DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id VARCHAR(10) PRIMARY KEY,
    customer_name VARCHAR(50),
    city VARCHAR(50)
);

CREATE TABLE transactions (
    tran_id VARCHAR(10) PRIMARY KEY,
    customer_id VARCHAR(10),
    amount NUMERIC(12,2),
    status VARCHAR(20)
);


INSERT INTO customers VALUES
('C101', 'Rahul', 'Mumbai'),
('C102', 'Aisha', 'Pune'),
('C103', 'Karan', 'Mumbai'),
('C105', 'Neha', 'Bengaluru');

INSERT INTO transactions VALUES
('TXN001', 'C101', 1500, 'SUCCESS'),
('TXN002', 'C102', 2500, 'FAILED'),
('TXN003', 'C101', 5000, 'SUCCESS'),
('TXN004', 'C103', 800, 'SUCCESS'),
('TXN005', 'C104', 12000, 'PENDING');

SELECT * FROM customers;

SELECT * FROM transactions;