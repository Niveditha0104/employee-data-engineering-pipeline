
import pytest
import pandas as pd

from scripts.pipeline_quality import validate_employee_data


def valid_employee_data():
    return pd.DataFrame({
        "ID": [1, 2, 3],
        "Name": ["RAVI", "PRIYA", "SITA"],
        "Salary": [30000, 40000, 50000]
    })


# Test 1: Valid employee data
def test_valid_employee_data():
    df = valid_employee_data()

    assert validate_employee_data(df) is True


# Test 2: Empty dataset
def test_empty_data():
    df = pd.DataFrame(columns=["ID", "Name", "Salary"])

    with pytest.raises(ValueError, match="Employee data is empty"):
        validate_employee_data(df)


# Test 3: Duplicate employee IDs
def test_duplicate_ids():
    df = valid_employee_data()
    df.loc[1, "ID"] = 1

    with pytest.raises(ValueError, match="Duplicate employee IDs"):
        validate_employee_data(df)


# Test 4: Missing values
def test_missing_values():
    df = valid_employee_data()
    df.loc[0, "Name"] = None

    with pytest.raises(ValueError, match="Missing values"):
        validate_employee_data(df)


# Test 5: Blank employee names
def test_blank_names():
    df = valid_employee_data()
    df.loc[0, "Name"] = "   "

    with pytest.raises(ValueError, match="Blank employee names"):
        validate_employee_data(df)


# Test 6: Negative salaries
def test_negative_salary():
    df = valid_employee_data()
    df.loc[0, "Salary"] = -5000

    with pytest.raises(ValueError, match="Negative salaries"):
        validate_employee_data(df)

# Test 7: Missing required column
def test_missing_required_column():
    df = valid_employee_data()
    df = df.drop(columns=["Salary"])

    with pytest.raises(ValueError, match="Missing required column"):
        validate_employee_data(df)

# Test 8: Non-numeric salary
def test_non_numeric_salary():
    df = valid_employee_data()
    df["Salary"] = df["Salary"].astype(object)
    df.loc[0, "Salary"] = "abc"

    with pytest.raises(ValueError, match="Salary must contain numeric values"):
        validate_employee_data(df)

# Test 9: Zero employee ID
def test_zero_employee_id():
    df = valid_employee_data()
    df.loc[0, "ID"] = 0

    with pytest.raises(ValueError, match="Employee IDs must be positive integers"):
        validate_employee_data(df)

# Test 10: Negative employee ID
def test_negative_employee_id():
    df = valid_employee_data()
    df.loc[0, "ID"] = -1

    with pytest.raises(ValueError, match="Employee IDs must be positive integers"):
        validate_employee_data(df)
