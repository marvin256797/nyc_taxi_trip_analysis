import requests
import pandas as pd
import os

def download_data():
    url = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2021-01.parquet"
    # Parquet is efficient; we'll read it directly
    df = pd.read_parquet(url)
    # Take first 50,000 rows to keep it fast
    df = df.head(50000)
    # Save as CSV in raw folder
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/trips.csv", index=False)
    print(f"Downloaded and saved {len(df)} rows to data/raw/trips.csv")

if __name__ == "__main__":
    download_data()