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


schema = StructType([
    StructField("tran_id", StringType(), False),
    StructField("customer_id", StringType(), False),
    StructField("amount", DecimalType(12, 2), True),
    StructField("status", StringType(), True),
    StructField("created_at", TimestampType(), True)
])