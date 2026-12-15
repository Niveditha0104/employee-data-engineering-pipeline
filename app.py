
import streamlit as st
import pandas as pd
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from scripts.data_cleaning import clean_dataframe

st.set_page_config(
    page_title="Employee Data Engineering Pipeline",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Employee Data Engineering Dashboard")

st.write(
    "An interactive dashboard for employee data cleaning, "
    "data quality reporting and salary analytics."
)

st.divider()

# Download sample dataset
st.subheader("Try the Dashboard")

sample_path = BASE_DIR / "data" / "raw" / "sample_employees.csv"
sample_df = pd.read_csv(sample_path)

st.download_button(
    label="Download Sample Employee CSV",
    data=sample_df.to_csv(index=False).encode("utf-8"),
    file_name="sample_employees.csv",
    mime="text/csv"
)

st.caption(
    "Download the sample file and upload it below, "
    "or upload your own employee CSV."
)

st.divider()

# Upload employee dataset
uploaded_file = st.file_uploader(
    "Upload Employee CSV",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        original_df = pd.read_csv(uploaded_file)

        if original_df.empty:
            st.warning("The uploaded CSV contains no employee records.")
            st.stop()

        st.subheader("1. Original Employee Data")
        st.dataframe(original_df, use_container_width=True)

        cleaned_df, report = clean_dataframe(original_df.copy())

        st.divider()
        st.subheader("2. Data Quality Report")
        st.dataframe(report, use_container_width=True)

        metrics = dict(zip(report["Metric"], report["Value"]))

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Original Records", metrics["Original Records"])
        col2.metric("Duplicate Rows Removed", metrics["Duplicate Records Removed"])
        col3.metric("Missing Salaries", metrics["Missing or Invalid Salaries Handled"])
        col4.metric("Clean Records", metrics["Final Records"])

        st.divider()
        st.subheader("3. Cleaned Employee Data")
        st.dataframe(cleaned_df, use_container_width=True)

        st.divider()
        st.subheader("4. Salary Analytics")

        if not cleaned_df.empty:

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Average Salary",
                f"₹{cleaned_df['Salary'].mean():,.2f}"
            )

            col2.metric(
                "Highest Salary",
                f"₹{cleaned_df['Salary'].max():,.2f}"
            )

            col3.metric(
                "Lowest Salary",
                f"₹{cleaned_df['Salary'].min():,.2f}"
            )

            st.write("### Employee Salary Comparison")
            st.bar_chart(cleaned_df.set_index("Name")["Salary"])

        else:
            st.warning("No valid employee records found.")

        st.divider()
        st.subheader("5. Download Cleaned Data")

        csv_data = cleaned_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Cleaned CSV",
            data=csv_data,
            file_name="clean_employees.csv",
            mime="text/csv"
        )

        st.success("Data processing completed successfully!")

    except Exception as error:
        st.error(f"Error processing employee data: {error}")

else:
    st.info("Upload an employee CSV file to start the pipeline.")
