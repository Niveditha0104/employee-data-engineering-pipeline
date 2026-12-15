
import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Create Spark session
spark = SparkSession.builder \
    .appName("EmployeeDataProcessing") \
    .master("local[*]") \
    .getOrCreate()

print("Spark started successfully!")

# Read employee CSV
df = spark.read.csv(
    "clean_employees.csv",
    header=True,
    inferSchema=True
)

# Display employee data
df.show()

# Display column names and data types
df.printSchema()

# Count records
print("Total records:", df.count())

# Transformation
high_salary = df.filter(col("Salary") > 30000)

print("Transformation created!")

# Action
print("Executing transformation:")
high_salary.show()

# Another action
print("Number of high salary employees:")
print(high_salary.count())

from pyspark.sql.functions import avg, sum, count

# Create department data
data = [
    (1, "Ravi", "IT", 30000),
    (2, "Priya", "HR", 40000),
    (3, "Arun", "IT", 25000),
    (4, "Sita", "HR", 50000),
    (5, "Kiran", "IT", 35000)
]

columns = ["ID", "Name", "Department", "Salary"]

dept_df = spark.createDataFrame(data, columns)

dept_df.show()

# Average salary department-wise
dept_df.groupBy("Department").agg(
    avg("Salary").alias("Average_Salary")
).show()

# Employee count department-wise
dept_df.groupBy("Department").agg(
    count("*").alias("Employee_Count")
).show()
print("IT employees earning above 30000:")

dept_df.filter(
    (col("Department") == "IT") & (col("Salary") > 30000)
).show()


# Stop Spark
spark.stop()
