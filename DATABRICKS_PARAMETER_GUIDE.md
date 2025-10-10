# Databricks Job Parameters - Deriving One Parameter from Another

## The Problem
You want to derive `SUBMISSION_TYPE` parameter based on the value of `datatype` parameter:
- If `datatype` = "IP" → `SUBMISSION_TYPE` = "INPATIENT"
- If `datatype` = "NIP" → `SUBMISSION_TYPE` = "OUTPATIENT"

## Important Note
**Databricks job parameters do NOT support conditional expressions or dynamic derivation at the job configuration level.** Parameters are static values set when the job is triggered.

## Solutions

### Solution 1: Handle Mapping in Code (Recommended)
Only pass `datatype` as a job parameter and derive `SUBMISSION_TYPE` in your code.

**In your Databricks notebook:**

```python
# Get the datatype parameter
datatype = dbutils.widgets.get("datatype")

# Derive SUBMISSION_TYPE
datatype_mapping = {
    "IP": "INPATIENT",
    "NIP": "OUTPATIENT"
}

submission_type = datatype_mapping.get(datatype)

if not submission_type:
    raise ValueError(f"Invalid datatype: {datatype}")

print(f"Using SUBMISSION_TYPE: {submission_type}")

# Use submission_type in your processing logic
# ...your code here...
```

**Job Configuration:**
```json
{
  "parameters": {
    "datatype": "IP"
  }
}
```

---

### Solution 2: Use Databricks Workflows with Conditional Tasks

Create a workflow with conditional tasks that run based on the datatype value.

**Workflow Definition (JSON):**
```json
{
  "tasks": [
    {
      "task_key": "process_inpatient",
      "condition_task": {
        "left": "{{job.parameters.datatype}}",
        "op": "EQUAL_TO",
        "right": "IP"
      },
      "notebook_task": {
        "notebook_path": "/path/to/notebook",
        "base_parameters": {
          "datatype": "IP",
          "SUBMISSION_TYPE": "INPATIENT"
        }
      }
    },
    {
      "task_key": "process_outpatient",
      "condition_task": {
        "left": "{{job.parameters.datatype}}",
        "op": "EQUAL_TO",
        "right": "NIP"
      },
      "notebook_task": {
        "notebook_path": "/path/to/notebook",
        "base_parameters": {
          "datatype": "NIP",
          "SUBMISSION_TYPE": "OUTPATIENT"
        }
      }
    }
  ]
}
```

---

### Solution 3: Init Script or Setup Notebook

Create a setup/init notebook that derives the parameter and passes it to downstream notebooks.

**Setup Notebook:**
```python
# Notebook: setup_parameters
datatype = dbutils.widgets.get("datatype")

datatype_mapping = {
    "IP": "INPATIENT",
    "NIP": "OUTPATIENT"
}

submission_type = datatype_mapping[datatype]

# Return the value to be used by downstream tasks
dbutils.jobs.taskValues.set(key="submission_type", value=submission_type)
```

**Main Notebook:**
```python
# Notebook: main_processing
datatype = dbutils.widgets.get("datatype")

# Get the derived value from the setup task
submission_type = dbutils.jobs.taskValues.get(
    taskKey="setup_parameters",
    key="submission_type"
)

print(f"Processing with SUBMISSION_TYPE: {submission_type}")
```

---

### Solution 4: Pass Both Parameters (Less Ideal)

Pass both parameters when triggering the job, but validate the mapping in code.

**Job Configuration:**
```json
{
  "parameters": {
    "datatype": "IP",
    "SUBMISSION_TYPE": "INPATIENT"
  }
}
```

**Validation in Code:**
```python
datatype = dbutils.widgets.get("datatype")
submission_type = dbutils.widgets.get("SUBMISSION_TYPE")

# Validate the mapping
expected_mapping = {
    "IP": "INPATIENT",
    "NIP": "OUTPATIENT"
}

expected_submission_type = expected_mapping.get(datatype)

if submission_type != expected_submission_type:
    raise ValueError(
        f"Invalid parameter combination: datatype={datatype} "
        f"should have SUBMISSION_TYPE={expected_submission_type}, "
        f"but got {submission_type}"
    )
```

---

## Recommendation

**Use Solution 1** - It's the simplest and most maintainable approach:
1. Only pass `datatype` as a job parameter
2. Derive `SUBMISSION_TYPE` in your code using a mapping dictionary
3. This keeps the logic in one place and reduces parameter management overhead

See `databricks_parameter_mapping.py` for a complete implementation example.

---

## Example Job Trigger (using Databricks CLI or API)

```bash
# Using Databricks CLI
databricks jobs run-now --job-id <job-id> --python-params '{"datatype": "IP"}'

# Using Databricks REST API
curl -X POST \
  https://<databricks-instance>/api/2.1/jobs/run-now \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  -d '{
    "job_id": <job-id>,
    "notebook_params": {
      "datatype": "IP"
    }
  }'
```
