import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    upper,
    trim,
    row_number
)
from pyspark.sql.window import Window
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    DecimalType,
    TimestampType
)

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
os.environ["HADOOP_HOME"] = r"C:\hadoop"
os.environ["PATH"] += os.pathsep + r"C:\hadoop\bin"


spark = (
    SparkSession.builder
    .appName("PayStream")
    .master("local[*]")
    .getOrCreate()
)

schema = StructType([
    StructField("tran_id", StringType(), True),
    StructField("customer_id", StringType(), True),
    StructField("amount", DecimalType(12, 2), True),
    StructField("status", StringType(), True),
    StructField("mode", StringType(), True),
    StructField("city", StringType(), True),
    StructField("created_at", TimestampType(), True)
])

df = spark.read.csv(
    "Transaction.csv",
    header=True,
    schema=schema
)

df = (
    df.withColumn("status", upper(trim(col("status"))))
      .withColumn("mode", upper(trim(col("mode"))))
      .withColumn("city", trim(col("city")))
)

df = df.filter(
    col("tran_id").isNotNull() &
    col("customer_id").isNotNull() &
    col("amount").isNotNull() &
    (col("amount") > 0) &
    col("created_at").isNotNull()
)

df = df.filter(
    col("status").isin("SUCCESS", "FAILED", "PENDING")
)

window_spec = (
    Window
    .partitionBy("tran_id")
    .orderBy(col("created_at").desc())
)

df = (
    df.withColumn(
        "row_num",
        row_number().over(window_spec)
    )
    .filter(col("row_num") == 1)
    .drop("row_num")
)

df.write \
    .mode("overwrite") \
    .parquet("customer_transactions_clean.parquet")