
import logging
import pandas as pd
from pathlib import Path

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = BASE_DIR / "data" / "raw" / "employee.csv"
output_file = BASE_DIR / "data" / "processed" / "clean_employees.csv"


def clean_dataframe(df):
    """Clean employee data and generate a data quality report."""

    df = df.copy()

    required_columns = ["ID", "Name", "Salary"]

    if not all(col in df.columns for col in required_columns):
        raise ValueError("Required columns are missing!")

    original_count = len(df)

    duplicate_count = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

    missing_salary_count = int(df["Salary"].isna().sum())
    df["Salary"] = df["Salary"].fillna(0)

    df["Name"] = (
        df["Name"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.upper()
    )

    negative_count = int((df["Salary"] < 0).sum())
    df = df[df["Salary"] >= 0].copy()

    df["ID"] = pd.to_numeric(df["ID"], errors="coerce")
    df = df.dropna(subset=["ID"]).copy()

    df = df[
        (df["ID"] > 0) &
        (df["ID"] % 1 == 0) &
        (df["Name"] != "")
    ].copy()

    df["ID"] = df["ID"].astype(int)

    final_count = len(df)

    report = pd.DataFrame({
        "Metric": [
            "Original Records",
            "Duplicate Records Removed",
            "Missing or Invalid Salaries Handled",
            "Negative Salary Records Removed",
            "Final Records"
        ],
        "Value": [
            original_count,
            duplicate_count,
            missing_salary_count,
            negative_count,
            final_count
        ]
    })

    return df, report


def clean_employee_data():
    """Clean employee CSV and save pipeline outputs."""

    df = pd.read_csv(input_file)

    cleaned_df, report = clean_dataframe(df)

    output_file.parent.mkdir(parents=True, exist_ok=True)

    cleaned_df.to_csv(output_file, index=False)

    report_file = output_file.parent / "data_quality_report.csv"
    report.to_csv(report_file, index=False)

    logger.info(
        "Data cleaning completed. Records remaining: %d",
        len(cleaned_df)
    )

    return cleaned_df
