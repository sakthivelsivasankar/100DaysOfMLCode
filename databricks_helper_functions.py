"""
Helper functions for deriving Databricks job parameters
"""

def get_submission_type(datatype: str) -> str:
    """
    Derive SUBMISSION_TYPE based on datatype parameter.
    
    Args:
        datatype: The data type ('IP' or 'NIP')
        
    Returns:
        str: The submission type ('INPATIENT' or 'OUTPATIENT')
        
    Raises:
        ValueError: If datatype is not recognized
    """
    mapping = {
        "IP": "INPATIENT",
        "NIP": "OUTPATIENT"
    }
    
    if datatype not in mapping:
        raise ValueError(
            f"Invalid datatype: '{datatype}'. "
            f"Expected one of: {list(mapping.keys())}"
        )
    
    return mapping[datatype]


# Example usage in a Databricks notebook:
# ---------------------------------------------
# 
# # Import the function
# from databricks_helper_functions import get_submission_type
# 
# # Get parameter from job
# datatype = dbutils.widgets.get("datatype")
# 
# # Derive SUBMISSION_TYPE
# SUBMISSION_TYPE = get_submission_type(datatype)
# 
# print(f"Processing {datatype} data with submission type: {SUBMISSION_TYPE}")


# Alternative: Using Databricks Task Values (for multi-task workflows)
# ---------------------------------------------------------------------
# If you have a multi-task workflow, you can:
# 1. Create a setup task that derives the value
# 2. Pass it to downstream tasks using task values

def setup_parameters():
    """
    Setup task that derives parameters for downstream tasks.
    Use with dbutils.jobs.taskValues.set()
    """
    import json
    
    # Get input parameter
    datatype = dbutils.widgets.get("datatype")
    
    # Derive SUBMISSION_TYPE
    SUBMISSION_TYPE = get_submission_type(datatype)
    
    # Set task value for downstream tasks
    dbutils.jobs.taskValues.set(key="SUBMISSION_TYPE", value=SUBMISSION_TYPE)
    dbutils.jobs.taskValues.set(key="datatype", value=datatype)
    
    print(f"Set SUBMISSION_TYPE={SUBMISSION_TYPE} for datatype={datatype}")
    
    return {
        "datatype": datatype,
        "SUBMISSION_TYPE": SUBMISSION_TYPE
    }


# In downstream tasks, retrieve the value:
# -----------------------------------------
# SUBMISSION_TYPE = dbutils.jobs.taskValues.get(
#     taskKey="setup_task",
#     key="SUBMISSION_TYPE"
# )
