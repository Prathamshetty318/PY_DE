from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window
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

window_spec = Window.partitionBy("customer_id")

result = transactions_df.withColumn(
    "total_amount", sum("amount").over(window_spec))

result.show()


window_spec = Window.partitionBy(
    "customer_id"
).orderBy(
    col("amount").desc()
)

result = df.withColumn(
    "row_num",
    row_number().over(window_spec)
)


window_spec = Window.orderBy(col("amount").desc())

df.withColumn(
    "ranking",
    rank().over(window_spec)
).show()

result = df.withColumn(
    "next_amount",
    lead("amount", 1).over(window_spec)
)

'''
Requirement	PySpark
Inner join	.join(df, key, "inner")
Left join	.join(df, key, "left")
Left semi	.join(df, key, "left_semi")
Left anti	.join(df, key, "left_anti")
Group data	.groupBy()
Multiple aggregations	.agg()
Sum	sum()
Average	avg()
Unique count	countDistinct()
Window definition	Window.partitionBy()
Sort window	Window.orderBy()
Sequential numbering	row_number()
Ranking with gaps	rank()
Ranking without gaps	dense_rank()
Previous row	lag()
Next row	lead()
Running total	sum().over(window)
Broadcast join	broadcast(df)
Execution plan	.explain("formatted")'''