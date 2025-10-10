"""
Databricks Parameter Mapping Example
Derives SUBMISSION_TYPE from datatype parameter
"""

import sys


def get_submission_type(datatype):
    """
    Derive SUBMISSION_TYPE based on datatype value
    
    Args:
        datatype (str): The data type parameter value
        
    Returns:
        str: The derived SUBMISSION_TYPE value
    """
    datatype_mapping = {
        "IP": "INPATIENT",
        "NIP": "OUTPATIENT"
    }
    
    submission_type = datatype_mapping.get(datatype.upper() if datatype else None)
    
    if submission_type is None:
        raise ValueError(f"Invalid datatype: '{datatype}'. Expected 'IP' or 'NIP'")
    
    return submission_type


# Example usage in a Databricks notebook
if __name__ == "__main__":
    # Method 1: Using dbutils (when running in Databricks notebook)
    try:
        # Get parameter from job/notebook widget
        datatype = dbutils.widgets.get("datatype")
        
        # Derive SUBMISSION_TYPE
        submission_type = get_submission_type(datatype)
        
        # You can now use submission_type in your code
        print(f"datatype: {datatype}")
        print(f"Derived SUBMISSION_TYPE: {submission_type}")
        
        # Optional: Set it as a widget for downstream notebooks
        dbutils.widgets.text("SUBMISSION_TYPE", submission_type)
        
    except NameError:
        # dbutils not available (running locally)
        print("Running in local mode...")
        
        # Method 2: Using command-line arguments (for local testing)
        if len(sys.argv) > 1:
            datatype = sys.argv[1]
            submission_type = get_submission_type(datatype)
            print(f"datatype: {datatype}")
            print(f"Derived SUBMISSION_TYPE: {submission_type}")
        else:
            print("Usage: python databricks_parameter_mapping.py <datatype>")
            print("Example: python databricks_parameter_mapping.py IP")


# Alternative: Function to use in your main processing logic
def process_with_derived_params(datatype):
    """
    Main processing function that derives and uses SUBMISSION_TYPE
    
    Args:
        datatype (str): The data type parameter
    """
    submission_type = get_submission_type(datatype)
    
    # Your business logic here
    print(f"Processing with datatype={datatype} and SUBMISSION_TYPE={submission_type}")
    
    # Example: Different logic based on submission type
    if submission_type == "INPATIENT":
        # Handle inpatient data
        print("Processing inpatient data...")
    elif submission_type == "OUTPATIENT":
        # Handle outpatient data
        print("Processing outpatient data...")
    
    return submission_type
