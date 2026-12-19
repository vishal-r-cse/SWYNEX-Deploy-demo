# SWYNEX Task 2 - Deploy Demo

## Project Overview

This project demonstrates a simulated cloud deployment workflow using a local Streamlit sandbox environment.

It uses fictional practice data supplied for the SWYNEX Cloud Computing Internship.

**Important:** This is a local sandbox demonstration. It is not connected to production cloud infrastructure.

## Objectives

- Run a demo application in a local sandbox.
- Validate the supplied practice dataset.
- Detect empty inputs and constraint violations.
- Generate a separate validated output.
- Document the workflow and validation evidence.

## Technology Stack

- Python
- Streamlit
- Pandas
- Visual Studio Code

## Project Structure

```text
SWYNEX-Deploy-demo/
|-- data/
|   |-- original/
|   |-- baseline/
|   |-- processed/
|-- src/
|   |-- app.py
|   |-- validate_data.py
|-- validation/
|   |-- validation-template.csv
|   |-- validation-results.csv
|-- evidence/
|   |-- screenshots/
|-- docs/
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Setup Instructions

Clone the repository:

```powershell
git clone https://github.com/vishal-r-cse/SWYNEX-Deploy-demo.git
cd SWYNEX-Deploy-demo
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Run Data Validation

```powershell
python src/validate_data.py
```

Generated files:

- `data/processed/validated-output.csv`
- `validation/validation-results.csv`

## Run the Local Demo

```powershell
python -m streamlit run src/app.py
```

Open `http://localhost:8501` in your browser.

## Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Missing or empty input | PASS |
| T03 | Constraint violation | PASS |

**Overall result: 3/3 tests passed.**

The normal dataset contains 24 records and 5 fields.

## Data and Assumptions

- Original practice data is preserved separately.
- Processed output is stored independently.
- Empty datasets are rejected.
- Negative request values are rejected.
- The supplied fictional data is used for testing.
- No currency is assumed for the `unit_cost` field.
- No production credentials or secrets are used.

## Limitations

- Deployment is simulated locally using Streamlit.
- No public cloud infrastructure is connected.
- The dataset is fictional and intended for learning.

## Evidence

Screenshots of the dashboard and validation results are available in `evidence/screenshots/`.

## Internship Details

**Organization:** SWYNEX Technologies  
**Program:** Cloud Computing Internship  
**Task:** Task 2 - Deploy Demo
