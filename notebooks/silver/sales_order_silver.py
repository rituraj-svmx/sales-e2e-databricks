# Databricks notebook source
from pyspark.sql.functions import col, explode

orders_df = (
    spark.table("sales.sales_order_bronze")
    .select(
        col("customer_id"), 
        explode(col("clicked_items")).alias("items")
    ).
    select(
        "customer_id",
        col("items")[0].alias("product_id"),
        col("items")[1].alias("click_count")
)
)

# COMMAND ----------

silver_df = orders_df.filter(
    (col("product_id").isNotNull()) &
    (col("click_count") > 0)
)

# COMMAND ----------

display(silver_df)

# COMMAND ----------

silver_df.write.format("delta").mode("overwrite").saveAsTable("sales.sales_silver")

# COMMAND ----------

spark.sql("select * from sales.sales_silver limit 10").display()

# COMMAND ----------

