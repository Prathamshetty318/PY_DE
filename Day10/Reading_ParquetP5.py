import sys
import os
from pyspark.sql import SparkSession
import json

os.environ["PYSPARK_PYTHON"] =sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
os.environ["HADOOP_HOME"] = r"C:\hadoop"
os.environ["PATH"] += os.pathsep + r"C:\hadoop\bin"

Session = (
    SparkSession.builder
    .appName("payStream")
    .master("local[*]")
    .getOrCreate()
)

'''
df = Session.read.parquet(
    "transaction.parquet")

df.printSchema()
df.show()

#this select statement is used to select the columns from the dataframe and show the data in the dataframe
from pyspark.sql.functions import col

df.select(
    "tran_id",
    "amount",
    "status"
).show()

df.select(
    col("tran_id"),
    col("amount"),
    col("status")
).show()

df.select(
    col("tran_id"),
    col("amount"),
    (col("amount") * 0.18).alias("tax")
).show() 
#this creates col name as tax and calculates the tax amount based on the amount column

#Filtering records — filter() and where()

df.filter(
    col("status") == "SUCCESS"
).show()

df.where(
    col("amount") > 1000
).show()

df.filter(
    (col("status") == "SUCCESS") &
    (col("mode") == "UPI") &
    (col("amount") > 1000)
).show()

#Adding columns — withColumn()

df = df.withColumn(
    "transaction_fee",
    col("amount") * 0.02
)'''



clean_df = Session.read.parquet("customer_transactions_clean.parquet")
print(clean_df.count())
