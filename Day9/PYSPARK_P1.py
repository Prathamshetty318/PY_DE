import os
import sys
from pyspark.sql import SparkSession

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = (
    SparkSession.builder
    .appName("PayStream")
    .master("local[*]")
    .getOrCreate()
)

print("Spark started successfully! Version:", spark.version)

df = spark.createDataFrame([("PayStream", 100)], ["app", "amount"])
df.show()

spark.stop()
