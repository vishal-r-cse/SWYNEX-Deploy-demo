
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_DIR / "data" / "original" / "practice-data.csv"
OUTPUT_FILE = PROJECT_DIR / "data" / "processed" / "validated-output.csv"
RESULT_FILE = PROJECT_DIR / "validation" / "validation-results.csv"

REQUIRED_COLUMNS = [
    "component",
    "environment",
    "requests",
    "storage_gb",
    "unit_cost",
]

ALLOWED_COMPONENTS = {"compute", "storage", "network"}
ALLOWED_ENVIRONMENTS = {"local", "preview"}


def validate_dataframe(df):
    errors = []

    if df.empty:
        errors.append("Input dataset is empty.")
        return errors

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        errors.append(f"Missing columns: {missing_columns}")
        return errors

    if df[REQUIRED_COLUMNS].isnull().any().any():
        errors.append("Missing values found.")

    if not df["component"].isin(ALLOWED_COMPONENTS).all():
        errors.append("Invalid component value.")

    if not df["environment"].isin(ALLOWED_ENVIRONMENTS).all():
        errors.append("Invalid environment value.")

    for column in ["requests", "storage_gb", "unit_cost"]:
        numeric_values = pd.to_numeric(df[column], errors="coerce")

        if numeric_values.isnull().any():
            errors.append(f"{column} contains non-numeric values.")
        elif (numeric_values < 0).any():
            errors.append(f"{column} contains negative values.")

    requests = pd.to_numeric(df["requests"], errors="coerce")
    if requests.notna().all() and not (requests % 1 == 0).all():
        errors.append("Requests must contain whole numbers.")

    return errors


def run_validation():
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)

    results = []

    # T01: Normal input
    original_df = pd.read_csv(INPUT_FILE)
    errors = validate_dataframe(original_df)

    results.append({
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "PASS - valid dataset accepted",
        "observed": (
            "PASS - dataset accepted"
            if not errors else f"FAIL - {errors}"
        ),
        "pass_fail": "PASS" if not errors else "FAIL",
        "evidence": f"Rows checked: {len(original_df)}",
    })

    if errors:
        raise ValueError(f"Normal input validation failed: {errors}")

    original_df.to_csv(OUTPUT_FILE, index=False)

    # T02: Empty input
    empty_df = pd.DataFrame(columns=REQUIRED_COLUMNS)
    empty_errors = validate_dataframe(empty_df)

    results.append({
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "FAIL - empty dataset rejected",
        "observed": (
            "PASS - empty dataset correctly rejected"
            if empty_errors else "FAIL - empty dataset accepted"
        ),
        "pass_fail": "PASS" if empty_errors else "FAIL",
        "evidence": str(empty_errors),
    })

    # T03: Constraint violation
    invalid_df = original_df.copy()
    invalid_df.loc[0, "requests"] = -1
    invalid_errors = validate_dataframe(invalid_df)

    results.append({
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "FAIL - negative requests rejected",
        "observed": (
            "PASS - negative requests correctly rejected"
            if invalid_errors else "FAIL - negative requests accepted"
        ),
        "pass_fail": "PASS" if invalid_errors else "FAIL",
        "evidence": str(invalid_errors),
    })

    results_df = pd.DataFrame(results)
    results_df.to_csv(RESULT_FILE, index=False)

    print("\nSWYNEX TASK 2 - DATA VALIDATION")
    print("--------------------------------")
    print(results_df.to_string(index=False))
    print("--------------------------------")
    print(f"Validated output: {OUTPUT_FILE}")
    print(f"Validation results: {RESULT_FILE}")
    print(
        f"Overall: {'PASS' if (results_df['pass_fail'] == 'PASS').all() else 'FAIL'}"
    )


if __name__ == "__main__":
    run_validation()
