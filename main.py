
import logging
from pathlib import Path

from scripts.data_cleaning import clean_employee_data
from scripts.pipeline_quality import validate_employee_data
from scripts.load_to_mysql import load_employee_data


# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Create logs folder if it doesn't exist
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

logger = logging.getLogger(__name__)


def run_pipeline():

    try:
        logger.info("Employee pipeline started")

        # Step 1: Clean employee data
        logger.info("Starting data cleaning")
        df = clean_employee_data()

        # Step 2: Validate employee data
        logger.info("Starting data quality checks")
        validate_employee_data(df)

        # Step 3: Load data into MySQL
        logger.info("Starting MySQL loading")
        load_employee_data(df)

        logger.info("Employee pipeline completed successfully")
        print("\nEmployee pipeline completed successfully!")

    except Exception:
        logger.exception("Employee pipeline failed")
        print("\nEmployee pipeline failed. Check logs/pipeline.log")
        raise


if __name__ == "__main__":
    run_pipeline()
