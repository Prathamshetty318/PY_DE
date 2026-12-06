import sys
import os
from pyspark.sql import SparkSession
import json

os.environ["PYSPARK_PYTHON"] =sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

Session = (
    SparkSession.builder
    .appName("payStream")
    .master("local[*]")
    .getOrCreate()
)

df = Session.read.json(
    "transaction.json")

df.printSchema()
df.show()


#for multiline json file we can use the below code
#df = Session.read.json.option ("multiline","true").json("transaction.json")
