import os 
import sys
from pyspark.sql import SparkSession
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    DecimalType,
    TimestampType
)

os.environ["PYSPARK_PYTHON"]= sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = (
    SparkSession.builder
    .appName("PayStream")
    .master("local[*]")
    .getOrCreate()
)



data = [
    ("TXN001", "C101", 1500, "SUCCESS", "UPI", "Mumbai"),
    ("TXN002", "C102", 2500, "FAILED", "CARD", "Pune"),
    ("TXN003", "C103", 800, "SUCCESS", "UPI", "Mumbai"),
    ("TXN004", "C104", 3000, "PENDING", "CARD", "Bengaluru"),
    ("TXN005", "C101", 1200, "SUCCESS", "UPI", "Pune")
]

columns = [
    "tran_id",
    "customer_id",
    "amount",
    "status",
    "mode",
    "city"
]

df = spark.createDataFrame(data, columns)

df.show()