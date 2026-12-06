Renaming columns

df = df.withColumnRenamed(
    "tran_id",
    "transaction_id"
)

Dropping columns

df = df.drop("city")

Import functions:

from pyspark.sql.functions import *

String functions

from pyspark.sql.functions import (
    upper,
    lower,
    trim,
    concat,
    length
)

df = df.withColumn(
    "status",
    upper(trim(col("status")))
)

df.select(
    upper(col("city")),
    lower(col("status")),
    length(col("tran_id"))
).show()

Numeric functions

from pyspark.sql.functions import (
    round,
    abs,
    ceil,
    floor
)

df.select(
    round(col("amount"), 2),
    abs(col("amount")),
    ceil(col("amount")),
    floor(col("amount"))
).show()

Date and timestamp functions

from pyspark.sql.functions import (
    current_date,
    current_timestamp,
    year,
    month,
    day,
    to_date,
    date_format
)

df = df.withColumn(
    "transaction_date",
    to_date(col("created_at"))
)

df = df.withColumn(
    "transaction_month",
    month(col("created_at"))
)

df = df.withColumn(
    "transaction_year",
    year(col("created_at"))
)

df.select(
    date_format(
        col("created_at"),
        "yyyy-MM"
    ).alias("year_month")
).show()

from pyspark.sql.functions import when

df = df.withColumn(
    "is_success",
    when(col("status") == "SUCCESS", True)
    .otherwise(False)
)

#Handling NULL values

df.filter(
    col("amount").isNull()
).show()

df.filter(
    col("amount").isNotNull()
).show()

#Count null values

from pyspark.sql.functions import sum, when

df.select(
    sum(
        when(col("amount").isNull(), 1)
        .otherwise(0)
    ).alias("null_amount_count")
).show()

#Drop null records

df = df.dropna()

df = df.dropna(
    subset=["tran_id", "amount"]
)

Fill null values

df = df.fillna({
    "city": "UNKNOWN",
    "status": "UNKNOWN",
    "amount": 0
})

#Handling duplicate records..

df = df.dropDuplicates()

df = df.dropDuplicates(
    ["tran_id"]
)

#Grouping and aggregation

from pyspark.sql.functions import sum, count, avg

df.groupBy("city").agg(
    sum("amount").alias("total_revenue")
).show()

#Multiple aggregations

df.groupBy("city").agg(
    sum("amount").alias("total_amount"),
    count("tran_id").alias("total_transactions"),
    avg("amount").alias("average_amount")
).show()

#Grouping by multiple columns

df.groupBy(
    "city",
    "mode"
).agg(
    sum("amount").alias("total_amount")
).show()

#Sorting data
#Use orderBy() or sort().

df.orderBy(
    col("amount").desc()
).show()

df.orderBy(
    col("amount").asc()
).show()

df.orderBy(
    col("city").asc(),
    col("amount").desc()
).show()

#Union and combining DataFrames

df_mumbai = spark.read.csv(
    "transactions_mumbai.csv",
    header=True,
    inferSchema=True
)

df_pune = spark.read.csv(
    "transactions_pune.csv",
    header=True,
    inferSchema=True
)

#combined_df = df_mumbai.union(df_pune)

#union() vs unionByName()

#union() combines columns by their positions.
#unionByName() matches columns by their names.

combined_df = df_mumbai.unionByName(
    df_pune
)

combined_df = df_mumbai.unionByName(
    df_pune,
    allowMissingColumns=True
)