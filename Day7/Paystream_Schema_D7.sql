CREATE TABLE dim_customer (
    customer_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id VARCHAR(50) NOT NULL,
    customer_name VARCHAR(100),
    city VARCHAR(100),
    valid_from TIMESTAMP NOT NULL,
    valid_to TIMESTAMP,
    is_current BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE dim_payment_mode (
    mode_key INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    mode VARCHAR(30) UNIQUE NOT NULL
);

CREATE TABLE dim_status (
    status_key INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    status VARCHAR(30) UNIQUE NOT NULL
);

CREATE TABLE dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE UNIQUE NOT NULL,
    day_number INT,
    month_number INT,
    month_name VARCHAR(20),
    quarter_number INT,
    year_number INT,
    day_of_week VARCHAR(20),
    is_weekend BOOLEAN
);

CREATE TABLE fact_transactions (
    tran_id VARCHAR(50) PRIMARY KEY,
    customer_key BIGINT REFERENCES dim_customer(customer_key),
    date_key INT REFERENCES dim_date(date_key),
    mode_key INT REFERENCES dim_payment_mode(mode_key),
    status_key INT REFERENCES dim_status(status_key),
    amount NUMERIC(12,2) NOT NULL,
    created_at TIMESTAMP NOT NULL
);