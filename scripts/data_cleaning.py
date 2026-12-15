
import logging
import pandas as pd
from pathlib import Path

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = BASE_DIR / "data" / "raw" / "employee.csv"
output_file = BASE_DIR / "data" / "processed" / "clean_employees.csv"



def clean_employee_data():

    df = pd.read_csv(input_file)
    logger.info("Employee CSV file loaded successfully")

    original_count = len(df)

    print("Original data:")
    print(df)

    required_columns = ["ID", "Name", "Salary"]

    if not all(col in df.columns for col in required_columns):
        raise ValueError("Required columns are missing!")

    print("\nMissing values:")
    print(df.isnull().sum())

    # Count and remove duplicate rows
    duplicate_count = int(df.duplicated().sum())
    df = df.drop_duplicates()
    logger.info("Duplicate records removed: %d", duplicate_count)

    # Convert salary into numeric values
    df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

    # Count missing or invalid salaries
    missing_salary_count = int(df["Salary"].isna().sum())
    df["Salary"] = df["Salary"].fillna(0)

    logger.info("Missing or invalid salaries handled: %d", missing_salary_count)

    # Standardize employee names
    df["Name"] = df["Name"].str.upper()

    # Remove negative salaries
    negative_count = int((df["Salary"] < 0).sum())

    if negative_count > 0:
        print(f"Warning: Found {negative_count} negative salaries!")
        df = df[df["Salary"] >= 0]

    final_count = len(df)

    # Save cleaned data
    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)

    # Create data quality report
    report_file = output_file.parent / "data_quality_report.csv"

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

    report.to_csv(report_file, index=False)

    logger.info("Data cleaning completed. Records remaining: %d", final_count)
    logger.info("Cleaned employee data saved successfully")
    logger.info("Data quality report saved successfully")

    print("\nData cleaning completed!")
    print("\nData Quality Report:")
    print(report)

    return df
