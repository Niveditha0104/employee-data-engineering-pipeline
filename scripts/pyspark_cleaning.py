
import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Create Spark session
spark = SparkSession.builder \
    .appName("DataCleaning") \
    .master("local[*]") \
    .getOrCreate()

# Employee data
data = [
    (1, "Ravi", 30000),
    (2, "Priya", None),
    (2, "Priya", None),
    (3, "Arun", 25000),
    (4, "Sita", 50000)
]

columns = ["ID", "Name", "Salary"]

# Create DataFrame
df = spark.createDataFrame(data, columns)

print("Original Data:")
df.show()

# Remove NULL salary records
clean_df = df.dropna(subset=["Salary"])

print("After removing NULL values:")
clean_df.show()

# Remove duplicate records
unique_df = clean_df.dropDuplicates()

print("After removing duplicates:")
unique_df.show()

# Replace remaining NULL salary values with 0
final_df = df.dropDuplicates().fillna({"Salary": 0})

print("After replacing NULL values:")
final_df.show()

# Display partition count
print("Number of partitions:", final_df.rdd.getNumPartitions())
# Change partitions
repartitioned_df = final_df.repartition(4)

print("After repartition:", repartitioned_df.rdd.getNumPartitions())

# Reduce partitions
coalesced_df = repartitioned_df.coalesce(2)

print("After coalesce:", coalesced_df.rdd.getNumPartitions())
spark.stop()

