from pyspark.sql import SparkSession, functions as F
from pyspark.sql.window import Window

def main() -> None:
    spark = SparkSession.builder.appName("CustomerOrderSparkExample").getOrCreate()
    orders = spark.createDataFrame([
        (101, 1, 1200.50), (102, 2, 850.0), (103, 1, 300.0), (104, 3, 2200.0)
    ], ["order_id", "customer_id", "amount"])
    window = Window.partitionBy("customer_id").orderBy(F.desc("amount"))
    ranked = orders.withColumn("amount_rank", F.row_number().over(window))
    ranked.show()
    spark.stop()

if __name__ == "__main__":
    main()
