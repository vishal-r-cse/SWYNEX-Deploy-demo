# SWYNEX Task 2 - Deploy Demo



## Project Overview

This project demonstrates a simulated cloud deployment workflow using a local Streamlit sandbox environment.



It uses fictional practice data supplied for the SWYNEX Cloud Computing Internship. The project demonstrates dataset validation, processing, and a local dashboard.



\*\*Important:\*\* This is a local sandbox demonstration. It is not connected to a production cloud environment or real client infrastructure.



## Objectives

\- Run a demo application in a local sandbox.

\- Validate the supplied practice dataset.

\- Identify empty inputs and constraint violations.

\- Generate a separate validated output.

\- Document the workflow and validation evidence.



## Technology Stack

\- Python

\- Streamlit

\- Pandas

\- Visual Studio Code



## Project Structure

```text

SWYNEX-Deploy-demo/

â”œâ”€â”€ data/

â”‚   â”œâ”€â”€ original/

â”‚   â”œâ”€â”€ baseline/

â”‚   â””â”€â”€ processed/

â”œâ”€â”€ src/

â”‚   â”œâ”€â”€ app.py

â”‚   â””â”€â”€ validate\_data.py

â”œâ”€â”€ validation/

â”‚   â”œâ”€â”€ validation-template.csv

â”‚   â””â”€â”€ validation-results.csv

â”œâ”€â”€ docs/

â”œâ”€â”€ evidence/

â”‚   â””â”€â”€ screenshots/

â”œâ”€â”€ .gitignore

â”œâ”€â”€ requirements.txt

â””â”€â”€ README.md

```



## Setup Instructions



1\. Clone or download this repository.

2\. Open the project directory in PowerShell.

3\. Create a virtual environment:



```powershell

python -m venv .venv

```



4\. Activate the environment:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



5\. Install dependencies:



```powershell

pip install -r requirements.txt

```



## Run the Validation



```powershell

python src/validate\_data.py

```



The validation script checks the input dataset and generates:

\- `data/processed/validated-output.csv`

\- `validation/validation-results.csv`



## Run the Local Demo



```powershell

python -m streamlit run src/app.py

```



Open the local URL displayed in the terminal, normally:



`http://localhost:8501`



## Validation Results



| Test ID | Test Case | Result |

|---|---|---|

| T01 | Normal input | PASS |

| T02 | Missing or empty input | PASS |

| T03 | Constraint violation (negative requests) | PASS |



All three validation tests passed.



## Data and Assumptions

\- The dataset contains 24 fictional practice records and 5 fields.

\- Original input data is preserved separately from processed output.

\- Empty datasets are rejected.

\- Negative request values are rejected.

\- No real customer data, production credentials, or cloud secrets are used.

\- `unit\_cost` is retained as supplied; no currency is assumed.



## Limitations

\- Deployment is simulated locally using Streamlit.

\- No public cloud infrastructure or production services are connected.

\- The practice dataset is fictional and intended for learning and demonstration.



## Evidence

Screenshots of the running dashboard and validation results are stored in `evidence/screenshots/`.



## Internship

\*\*Organization:\*\* SWYNEX Technologies  

\*\*Program:\*\* Cloud Computing Internship  

\*\*Task:\*\* Task 2 - Deploy Demo



---



## Project Overview

This project demonstrates a simulated cloud deployment workflow using a local Streamlit sandbox environment.



It uses fictional practice data supplied for the SWYNEX Cloud Computing Internship. The project demonstrates dataset validation, processing, and a local dashboard.



\*\*Important:\*\* This is a local sandbox demonstration. It is not connected to a production cloud environment or real client infrastructure.



## Objectives

\- Run a demo application in a local sandbox.

\- Validate the supplied practice dataset.

\- Identify empty inputs and constraint violations.

\- Generate a separate validated output.

\- Document the workflow and validation evidence.



## Technology Stack

\- Python

\- Streamlit

\- Pandas

\- Visual Studio Code



## Project Structure

```text

SWYNEX-Deploy-demo/

â”œâ”€â”€ data/

â”‚   â”œâ”€â”€ original/

â”‚   â”œâ”€â”€ baseline/

â”‚   â””â”€â”€ processed/

â”œâ”€â”€ src/

â”‚   â”œâ”€â”€ app.py

â”‚   â””â”€â”€ validate\_data.py

â”œâ”€â”€ validation/

â”‚   â”œâ”€â”€ validation-template.csv

â”‚   â””â”€â”€ validation-results.csv

â”œâ”€â”€ docs/

â”œâ”€â”€ evidence/

â”‚   â””â”€â”€ screenshots/

â”œâ”€â”€ .gitignore

â”œâ”€â”€ requirements.txt

â””â”€â”€ README.md

```



## Setup Instructions



1\. Clone or download this repository.

2\. Open the project directory in PowerShell.

3\. Create a virtual environment:



```powershell

python -m venv .venv

```



4\. Activate the environment:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



5\. Install dependencies:



```powershell

pip install -r requirements.txt

```



## Run the Validation



```powershell

python src/validate\_data.py

```



The validation script checks the input dataset and generates:

\- `data/processed/validated-output.csv`

\- `validation/validation-results.csv`



## Run the Local Demo



```powershell

python -m streamlit run src/app.py

```



Open the local URL displayed in the terminal, normally:



`http://localhost:8501`



## Validation Results



| Test ID | Test Case | Result |

|---|---|---|

| T01 | Normal input | PASS |

| T02 | Missing or empty input | PASS |

| T03 | Constraint violation (negative requests) | PASS |



All three validation tests passed.



## Data and Assumptions

\- The dataset contains 24 fictional practice records and 5 fields.

\- Original input data is preserved separately from processed output.

\- Empty datasets are rejected.

\- Negative request values are rejected.

\- No real customer data, production credentials, or cloud secrets are used.

\- `unit\_cost` is retained as supplied; no currency is assumed.



## Limitations

\- Deployment is simulated locally using Streamlit.

\- No public cloud infrastructure or production services are connected.

\- The practice dataset is fictional and intended for learning and demonstration.



## Evidence

Screenshots of the running dashboard and validation results are stored in `evidence/screenshots/`.



## Internship

\*\*Organization:\*\* SWYNEX Technologies  

\*\*Program:\*\* Cloud Computing Internship  

\*\*Task:\*\* Task 2 - Deploy Demo



---




