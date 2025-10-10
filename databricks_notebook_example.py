# Databricks notebook source
"""
Example Databricks Notebook: Parameter Derivation
This notebook demonstrates how to derive SUBMISSION_TYPE from datatype parameter
"""

# COMMAND ----------

# MAGIC %md
# MAGIC # Parameter Derivation Example
# MAGIC 
# MAGIC This notebook shows how to derive `SUBMISSION_TYPE` from `datatype` parameter
# MAGIC 
# MAGIC ### Expected Job Parameters:
# MAGIC - `datatype`: Either "IP" or "NIP"
# MAGIC 
# MAGIC ### Derived Parameters:
# MAGIC - `SUBMISSION_TYPE`: "INPATIENT" or "OUTPATIENT"

# COMMAND ----------

# Create widget for datatype parameter (if running interactively)
dbutils.widgets.text("datatype", "IP", "Data Type (IP/NIP)")

# COMMAND ----------

# Get the datatype parameter
datatype = dbutils.widgets.get("datatype")

print(f"Input parameter - datatype: {datatype}")

# COMMAND ----------

# Define the mapping logic
def get_submission_type(datatype):
    """
    Derive SUBMISSION_TYPE based on datatype value
    
    Args:
        datatype (str): The data type parameter value
        
    Returns:
        str: The derived SUBMISSION_TYPE value
        
    Raises:
        ValueError: If datatype is not valid
    """
    datatype_mapping = {
        "IP": "INPATIENT",
        "NIP": "OUTPATIENT"
    }
    
    # Convert to uppercase for case-insensitive comparison
    datatype_upper = datatype.upper() if datatype else None
    
    submission_type = datatype_mapping.get(datatype_upper)
    
    if submission_type is None:
        valid_values = ", ".join(datatype_mapping.keys())
        raise ValueError(
            f"Invalid datatype: '{datatype}'. "
            f"Expected one of: {valid_values}"
        )
    
    return submission_type

# COMMAND ----------

# Derive SUBMISSION_TYPE
submission_type = get_submission_type(datatype)

print(f"Derived parameter - SUBMISSION_TYPE: {submission_type}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Process Data Based on Derived Parameter

# COMMAND ----------

# Example: Use the derived parameter in your processing logic
def process_data(datatype, submission_type):
    """
    Process data based on datatype and derived submission_type
    """
    print(f"\n{'='*60}")
    print(f"Processing Configuration:")
    print(f"  Data Type: {datatype}")
    print(f"  Submission Type: {submission_type}")
    print(f"{'='*60}\n")
    
    if submission_type == "INPATIENT":
        print("Processing INPATIENT data...")
        # Your inpatient-specific logic here
        # Example: Read from specific table
        # df = spark.read.table("healthcare.inpatient_claims")
        
    elif submission_type == "OUTPATIENT":
        print("Processing OUTPATIENT data...")
        # Your outpatient-specific logic here
        # Example: Read from specific table
        # df = spark.read.table("healthcare.outpatient_claims")
    
    print("\nProcessing complete!")
    
    return {
        "datatype": datatype,
        "submission_type": submission_type,
        "status": "success"
    }

# COMMAND ----------

# Execute the processing
result = process_data(datatype, submission_type)

print("\nResult:", result)

# COMMAND ----------

# Optional: Store the derived parameter for downstream notebooks
# This allows other notebooks in the same job to access the derived value
dbutils.jobs.taskValues.set(key="submission_type", value=submission_type)
dbutils.jobs.taskValues.set(key="datatype", value=datatype)

print(f"\nTask values set:")
print(f"  submission_type: {submission_type}")
print(f"  datatype: {datatype}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Example: Read Data with Derived Parameters

# COMMAND ----------

# Example showing how you might use these parameters to construct dynamic queries
def get_table_path(submission_type):
    """
    Get the appropriate table path based on submission type
    """
    table_mapping = {
        "INPATIENT": "healthcare.inpatient_claims",
        "OUTPATIENT": "healthcare.outpatient_claims"
    }
    return table_mapping.get(submission_type)


def get_filter_conditions(datatype, submission_type):
    """
    Get filter conditions based on parameters
    """
    conditions = {
        "claim_type": submission_type,
        "data_source": datatype
    }
    return conditions


# Example usage (commented out as tables may not exist)
# table_path = get_table_path(submission_type)
# filter_conditions = get_filter_conditions(datatype, submission_type)

# print(f"Table path: {table_path}")
# print(f"Filter conditions: {filter_conditions}")

# Read data with derived parameters
# df = spark.read.table(table_path)
# for column, value in filter_conditions.items():
#     df = df.filter(f"{column} = '{value}'")

# COMMAND ----------

print("\n✓ Notebook execution completed successfully!")
print(f"✓ Processed {datatype} data with {submission_type} submission type")
