# Databricks notebook source
# MAGIC %sql
# MAGIC select p.product_category,
# MAGIC sum(s.click_count * p.sales_price) as total_revenue
# MAGIC from sales.sales_silver s
# MAGIC join sales.products_silver p
# MAGIC on s.product_id = p.product_id
# MAGIC group by p.product_category
# MAGIC order by total_revenue desc
# MAGIC

# COMMAND ----------

