from pyspark.sql import SparkSession
from pyspark.sql.functions import *
import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = SparkSession.builder \
    .appName("PayStream") \
    .master("local[*]") \
    .getOrCreate()

transactions = [
    ("TXN001", "C101", 1500, "SUCCESS"),
    ("TXN002", "C102", 2000, "FAILED"),
    ("TXN003", "C103", 800, "SUCCESS"),
    ("TXN004", "C101", 1200, "SUCCESS"),
    ("TXN005", "C105", 500, "PENDING")
]

customers = [
    ("C101", "Rahul", "Mumbai"),
    ("C102", "Priya", "Pune"),
    ("C103", "Aman", "Delhi"),
    ("C104", "Neha", "Bangalore")
]

transactions_df = spark.createDataFrame(
    transactions,
    ["tran_id", "customer_id", "amount", "status"]
)

customers_df = spark.createDataFrame(
    customers,
    ["customer_id", "customer_name", "city"]
)

print(transactions_df.show())
print(customers_df.show())