'''df = spark.read.csv(
    "transactions.csv",
    header=True,
    inferSchema=True
)

#reading with explicit schema

df = spark.read.csv(
    "transactions.csv",
    header=True,
    schema=schema
)

#CSV with a different delimiter

df = spark.read.csv(
    "transactions.txt",
    header=True,
    sep="|"
)
'''

import os
import sys
from pyspark.sql import SparkSession

os.environ["PYSPARK_PYTHON"]= sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

session = (
    SparkSession.builder
    .appName("PayStream")
    .master("local[*]")
    .getOrCreate()
)

df = session.read.csv(
    "Transaction_data.csv",
    header=True,
    inferSchema=True
)

df.show()