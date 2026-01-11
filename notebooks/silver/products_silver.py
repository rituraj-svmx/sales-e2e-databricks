# Databricks notebook source
products_silver_df = (
    spark.table("sales.products_bronze")
)

# COMMAND ----------

from pyspark.sql.functions import col

products_silver_df = products_silver_df.filter(
    col("product_id").isNotNull() &
    col("sales_price").isNotNull()

)

# COMMAND ----------

products_silver_df.write.format("delta").mode("overwrite").saveAsTable("sales.products_silver")

# COMMAND ----------

spark.sql("select * from sales.products_silver limit 10").display()

# COMMAND ----------

