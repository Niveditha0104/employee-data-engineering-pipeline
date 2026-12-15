# End-to-End Employee Data Engineering Pipeline

## Project Overview
This project implements an end-to-end data engineering pipeline using Python, Pandas, MySQL, and PySpark.

The pipeline extracts data, cleans and transforms employee records, performs data quality validation, and loads the processed data into MySQL.

## Technologies Used
- Python
- Pandas
- MySQL
- PySpark
- SQL
- Pytest
- REST API
- Logging

## Project Architecture

1. Extract employee data from CSV and user data from a REST API.
2. Store raw data in the raw data folder.
3. Clean employee records using Pandas.
4. Generate a data quality report.
5. Validate the cleaned data.
6. Load employee records into MySQL.
7. Perform SQL analytics.
8. Run automated tests using Pytest.

## Project Structure

```text
API_Project/
├── data/
│   ├── raw/
│   └── processed/
├── logs/
├── scripts/
├── tests/
├── sql/
├── main.py
├── .env
├── .gitignore
└── README.md
```

## How to Run

1. Install the required Python packages.
2. Configure database credentials in `.env`.
3. Create the MySQL database and employees table.
4. Run the pipeline:

```bash
python main.py
```

5. Run automated tests:

```bash
python -m pytest -v
```

## Features
- CSV data extraction
- REST API data extraction
- Data cleaning and transformation
- Duplicate removal
- Missing and invalid salary handling
- Data quality reporting
- MySQL data loading
- SQL analytics
- Automated testing
- Logging and exception handling

## Future Enhancements
- Cloud-based data pipeline using Azure
- Incremental data loading
- Advanced PySpark transformations
- Data orchestration

## Architecture Diagram

```mermaid
flowchart TD
    A[Employee CSV] --> B[Python Data Extraction]
    C[JSONPlaceholder REST API] --> B
    B --> D[Raw Data Storage]
    D --> E[Pandas Data Cleaning]
    E --> F[Processed Employee Data]
    F --> G[Data Quality Validation]
    G --> H[MySQL Database]
    H --> I[SQL Analytics]

    J[Pytest] --> G
    K[PySpark Practice Scripts]
