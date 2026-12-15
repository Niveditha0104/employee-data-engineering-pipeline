
import logging
import pandas as pd

logger = logging.getLogger(__name__)


def validate_employee_data(df):

    # 1. Check whether data is empty
    if df.empty:
        raise ValueError("Employee data is empty")

    # 2. Check required columns
    required_columns = ["ID", "Name", "Salary"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    # 3. Check missing values
    if df[required_columns].isnull().any().any():
        raise ValueError("Missing values found")

    # 4. Check blank employee names
    if df["Name"].astype(str).str.strip().eq("").any():
        raise ValueError("Blank employee names found")

    # 5. Check duplicate employee IDs
    if df["ID"].duplicated().any():
        raise ValueError("Duplicate employee IDs found")

    # 6. Check employee IDs are positive integers
    if (
        not pd.api.types.is_numeric_dtype(df["ID"])
        or not pd.api.types.is_integer_dtype(df["ID"])
        or (df["ID"] <= 0).any()
    ):
        raise ValueError("Employee IDs must be positive integers")

    # 7. Check salaries are numeric
    if not pd.api.types.is_numeric_dtype(df["Salary"]):
       raise ValueError("Salary must contain numeric values")

    if not pd.api.types.is_numeric_dtype(df["Salary"]) or not pd.to_numeric(
           df["Salary"], errors="coerce"
         ).notna().all():
         raise ValueError("Salary must contain numeric values")


    # 8. Check negative salaries
    if (df["Salary"] < 0).any():
        raise ValueError("Negative salaries found")

    logger.info("All employee data quality checks passed")

    print("Data quality checks passed!")

    return True
