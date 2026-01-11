# Databricks notebook source
products_json_path = '/databricks-datasets/retail-org/products/'
products_df = spark.read.format("csv").option("inferschema", "true").option("header", "true").option("delimiter", ";").load(products_json_path)
products_df.printSchema()

# COMMAND ----------

display(products_df)

# COMMAND ----------

products_df.write.format("delta").mode("overwrite").saveAsTable("sales.products_bronze")

# COMMAND ----------

display(spark.sql("select * from sales.products_bronze limit 10"))

# COMMAND ----------

