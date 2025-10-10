# Databricks notebook source
# MAGIC %md
# MAGIC ## Deriving SUBMISSION_TYPE from datatype parameter

# COMMAND ----------
# Get the datatype parameter from the job
dbutils.widgets.text("datatype", "IP", "Data Type")
datatype = dbutils.widgets.get("datatype")

# Derive SUBMISSION_TYPE based on datatype
if datatype == "IP":
    SUBMISSION_TYPE = "INPATIENT"
elif datatype == "NIP":
    SUBMISSION_TYPE = "OUTPATIENT"
else:
    raise ValueError(f"Unknown datatype: {datatype}. Expected 'IP' or 'NIP'")

print(f"datatype: {datatype}")
print(f"SUBMISSION_TYPE: {SUBMISSION_TYPE}")

# COMMAND ----------
# Now use SUBMISSION_TYPE in your logic
# Example:
# df = spark.read.table(f"database.{SUBMISSION_TYPE}_table")
# ... rest of your code
