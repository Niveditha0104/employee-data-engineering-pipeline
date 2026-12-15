
import os
import logging
import mysql.connector
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))


def load_employee_data(df):

    connection = None
    cursor = None

    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        cursor = connection.cursor()

        query = """
        INSERT INTO employees (ID, Name, Salary)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
            Name = VALUES(Name),
            Salary = VALUES(Salary)
        """

        data = list(df.itertuples(index=False, name=None))
        cursor.executemany(query, data)

        connection.commit()

        logger.info("Employee records loaded into MySQL: %d", len(df))
        print("Data loaded successfully into MySQL!")

    except Exception:
        if connection and connection.is_connected():
            connection.rollback()

        logger.exception("MySQL loading failed")
        raise

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
