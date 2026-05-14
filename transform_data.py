import sqlite3
import pandas as pd

def transform_data():
    conn = sqlite3.connect("transform/trip_pipeline/trip_data.db")
    
    # SQL query to create daily aggregates
    query = """
    SELECT 
        date(tpep_pickup_datetime) as pickup_date,
        count(*) as total_trips,
        avg(trip_distance) as avg_distance_miles,
        avg(total_amount) as avg_fare,
        max(passenger_count) as max_passengers
    FROM raw_trips
    WHERE tpep_pickup_datetime IS NOT NULL
    GROUP BY 1
    ORDER BY 1
    """
    
    # Run the query and save result as a new table
    df_daily = pd.read_sql(query, conn)
    df_daily.to_sql("daily_trip_stats", conn, if_exists="replace", index=False)
    
    print(f"Created daily_trip_stats table with {len(df_daily)} rows")
    conn.close()

if __name__ == "__main__":
    transform_data()