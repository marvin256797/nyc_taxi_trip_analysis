import sqlite3
import pandas as pd

conn = sqlite3.connect("transform/trip_pipeline/trip_data.db")
df = pd.read_csv("data/raw/trips.csv")
df.to_sql("raw_trips", conn, if_exists="replace", index=False)
conn.close()
print("Loaded trips.csv into SQLite table 'raw_trips'")