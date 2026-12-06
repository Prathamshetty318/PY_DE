#Writing DataFrames to storage

import os
import sys
from pyspark.sql import SparkSession

os.environ["PYSPARK_PYTHON"] =sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = (
    SparkSession.builder
    .appName("payStream")
    .master("local[*]")
    .getOrCreate()
)

#writing csv file to storage
df.write\
    .mode("overwrite")\
    .option("header", "true")\
    .csv("output/transaction.csv")
    
#Writing JSON

df.write \
  .mode("overwrite") \
  .json("output/json")

#Writing Parquet

df.write \
  .mode("overwrite") \
  .parquet("output/parquet")


#Partitioning DataFrame output

df.write \
  .mode("overwrite") \
  .partitionBy("year", "month") \
  .parquet("output/transactions")

#UDF — User Defined Functions

from pyspark.sql.functions import udf
from pyspark.sql.types import StringType

def classify_transaction(amount):
    if amount >= 10000:
        return "HIGH"
    elif amount >= 5000:
        return "MEDIUM"
    return "LOW"

classify_udf = udf(
    classify_transaction,
    StringType()
)

df = df.withColumn(
    "category",
    classify_udf(col("amount"))
)