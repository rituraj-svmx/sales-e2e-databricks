# Databricks notebook source
sales_order_json_path = '/databricks-datasets/retail-org/sales_orders/'

orders_df = spark.read.json(sales_order_json_path)
display(orders_df.head(10))
orders_df.printSchema()

# COMMAND ----------

#create sales_order_bronze table

display(spark.sql("create schema if not exists sales"))

# COMMAND ----------

orders_df.write.format("delta").mode("overwrite").saveAsTable("sales.sales_order_bronze")

# COMMAND ----------

display(spark.sql("describe extended sales.sales_order_bronze"))

# COMMAND ----------

spark.sql("select * from sales.sales_order_bronze").display()

# COMMAND ----------

