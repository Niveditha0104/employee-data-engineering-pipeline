
import requests
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parents[1]

# Output location
output_file = BASE_DIR / "data" / "raw" / "users.csv"

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    users = response.json()

    if not users:
        raise ValueError("API returned no user records")

    df = pd.DataFrame(users)

    # Save raw API data
    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)

    print("API extraction successful!")
    print("Total records:", len(df))
    print("Saved to:", output_file)

except requests.exceptions.RequestException as error:
    raise RuntimeError(f"API extraction failed: {error}") from error
