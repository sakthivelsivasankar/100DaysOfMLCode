# Deriving Databricks Job Parameters

## Question
Can I write an expression in Databricks Job parameters to derive one parameter from another?

**Example:** If `datatype` = "IP", then `SUBMISSION_TYPE` = "INPATIENT"  
If `datatype` = "NIP", then `SUBMISSION_TYPE` = "OUTPATIENT"

## Answer
**No**, Databricks Job parameters do NOT support expressions or conditional logic in the job definition itself. Parameters are static key-value pairs.

## Solutions

### ✅ Solution 1: Derive in Code (Simplest & Recommended)

**Job Configuration:**
- Only define `datatype` as a job parameter

**In your notebook/code:**
```python
# Get the parameter
datatype = dbutils.widgets.get("datatype")

# Derive SUBMISSION_TYPE
if datatype == "IP":
    SUBMISSION_TYPE = "INPATIENT"
elif datatype == "NIP":
    SUBMISSION_TYPE = "OUTPATIENT"
else:
    raise ValueError(f"Unknown datatype: {datatype}")

# Use SUBMISSION_TYPE in your logic
print(f"Processing {SUBMISSION_TYPE} data")
```

**See:** `databricks_parameter_example.py`

---

### ✅ Solution 2: Use Helper Functions

Create reusable mapping logic:

```python
from databricks_helper_functions import get_submission_type

datatype = dbutils.widgets.get("datatype")
SUBMISSION_TYPE = get_submission_type(datatype)  # Returns "INPATIENT" or "OUTPATIENT"
```

**See:** `databricks_helper_functions.py`

---

### ✅ Solution 3: Multi-Task Workflow with Task Values

For complex workflows, use a setup task:

**Task 1 (Setup):**
```python
datatype = dbutils.widgets.get("datatype")
SUBMISSION_TYPE = "INPATIENT" if datatype == "IP" else "OUTPATIENT"

# Share with downstream tasks
dbutils.jobs.taskValues.set(key="SUBMISSION_TYPE", value=SUBMISSION_TYPE)
```

**Task 2+ (Processing):**
```python
# Retrieve from setup task
SUBMISSION_TYPE = dbutils.jobs.taskValues.get(
    taskKey="setup_task",
    key="SUBMISSION_TYPE"
)
```

---

### ❌ What Doesn't Work

**You CANNOT do this in Databricks Job UI:**
```
Parameter: datatype = "IP"
Parameter: SUBMISSION_TYPE = {{ "INPATIENT" if datatype == "IP" else "OUTPATIENT" }}  # ❌ NOT SUPPORTED
```

---

## Recommendation

Use **Solution 1** (derive in code) - it's simple, clear, and maintains all logic in your code where it's version-controlled and testable.

Only define the source parameter (`datatype`) in your job configuration, and derive the dependent parameter (`SUBMISSION_TYPE`) in your notebook code.

## Files Created
- `databricks_parameter_example.py` - Complete working example
- `databricks_helper_functions.py` - Reusable helper functions
- `databricks_workflow_example.json` - Example job configuration
