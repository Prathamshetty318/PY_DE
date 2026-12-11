from pyspark.sql import SparkSession
from pyspark.sql.functions import *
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

'''print(transactions_df.show())
print(customers_df.show())

inner_df = transactions_df.join(
    customers_df, 
    on="customer_id",
    how="inner"
    )

inner_df.show()
'''
''' types of joins
1. inner join
2. left join
3. right join
4. full outer join
5. semi join
6. anti join
7. cross join
'''

'''
#aggregation

transactions_df.groupBy("customer_id").sum("amount").show()

result = transactions_df.groupBy("customer_id").agg(
    sum("amount").alias("total_amount"),
    avg("amount").alias("average_amount"),
    count("*").alias("total_transactions")
)

result.show()


result = joined_df.groupBy(
    "city",
    "status"
).agg(
    sum("amount").alias("total_amount"),
    count("*").alias("transaction_count")
)

'''
'''
types of aggregations
1. sum
2. avg
3. count
4. min
5. max
6. countDistinct
7. approx_count_distinct
'''

#Conditional aggregation

'''
- Total successful transaction value.
- Total failed transaction value.
- Number of successful transactions.
- Number of failed transactions.
'''
#can use when()
'''
result = transactions_df.groupBy("customer_id").agg(

    sum(
        when(col("status") == "SUCCESS", col("amount"))
        .otherwise(0)
    ).alias("successful_amount"),

    sum(
        when(col("status") == "FAILED", col("amount"))
        .otherwise(0)
    ).alias("failed_amount"),

    sum(
        when(col("status") == "SUCCESS", 1)
        .otherwise(0)
    ).alias("successful_count"),

    sum(
        when(col("status") == "FAILED", 1)
        .otherwise(0)
    ).alias("failed_count")

)

result.show()
'''

df.rollup("city", "status").agg(
    sum("amount").alias("total_amount")
).show()

