
from pathlib import Path
import pandas as pd
import streamlit as st

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
ORIGINAL_FILE = BASE_DIR / "data" / "original" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "validated-output.csv"
RESULTS_FILE = BASE_DIR / "validation" / "validation-results.csv"

st.set_page_config(
    page_title="SWYNEX Task 2 - Deployment Demo",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ SWYNEX Cloud Computing Demo")
st.subheader("Task 2 – Local Sandbox Deployment")

st.info(
    "This is a local sandbox demonstration using fictional practice data. "
    "It is not connected to a production cloud environment."
)

# Load project files
if not ORIGINAL_FILE.exists():
    st.error("Original practice dataset not found.")
    st.stop()

original_df = pd.read_csv(ORIGINAL_FILE)

# Dashboard metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Original Records", len(original_df))

with col2:
    st.metric("Total Columns", len(original_df.columns))

with col3:
    st.metric("Missing Values", int(original_df.isnull().sum().sum()))

st.divider()

st.header("1. Original Practice Dataset")
st.dataframe(original_df, use_container_width=True)

st.header("2. Run Deployment Demo")

st.write(
    "Click below to check the local sandbox files and load the "
    "validated dataset."
)

if st.button("Run Deployment Demo", type="primary"):
    required_files = [
        ORIGINAL_FILE,
        OUTPUT_FILE,
        RESULTS_FILE
    ]

    missing_files = [str(file) for file in required_files if not file.exists()]

    if missing_files:
        st.error("Deployment check failed. Required files are missing.")
        for file in missing_files:
            st.write(file)
    else:
        validated_df = pd.read_csv(OUTPUT_FILE)
        results_df = pd.read_csv(RESULTS_FILE)

        st.success("Local sandbox deployment check completed successfully!")
        st.metric("Validated Records", len(validated_df))

        st.subheader("Validation Results")
        st.dataframe(results_df, use_container_width=True)

        st.subheader("Validated Output")
        st.dataframe(validated_df, use_container_width=True)

        csv_data = validated_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Validated Output CSV",
            data=csv_data,
            file_name="validated-output.csv",
            mime="text/csv"
        )

st.divider()

st.caption(
    "SWYNEX Technologies | Cloud Computing Internship | "
    "Task 2 – Deploy Demo | Local Sandbox"
)
