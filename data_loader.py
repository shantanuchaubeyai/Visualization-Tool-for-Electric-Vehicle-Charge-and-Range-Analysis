import pandas as pd
import sqlite3
import os

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

DB_NAME = "ev_database.db"
conn = sqlite3.connect(DB_NAME)

print("Loading CSV files into DataFrames...")
try:
    ev_india = pd.read_csv("data/EVIndia.csv")
    ev_models = pd.read_csv("data/ElectricCarData_Clean.csv")
    charging_stations = pd.read_csv("data/electric_vehicle_charging_station_list.csv")
    cheap_cars = pd.read_csv("data/Cheapestelectriccars-EVDatabase.csv")

    # Basic cleaning to ensure columns are good for our database
    # Strip whitespace from column names
    ev_india.columns = ev_india.columns.str.strip()
    ev_models.columns = ev_models.columns.str.strip()
    charging_stations.columns = charging_stations.columns.str.strip()
    cheap_cars.columns = cheap_cars.columns.str.strip()

    print("Writing DataFrames to SQLite...")
    ev_india.to_sql("ev_india", conn, if_exists="replace", index=False)
    ev_models.to_sql("ev_models", conn, if_exists="replace", index=False)
    charging_stations.to_sql("charging_stations", conn, if_exists="replace", index=False)
    cheap_cars.to_sql("cheap_cars", conn, if_exists="replace", index=False)

    print(f"All datasets successfully stored in database: {DB_NAME}")

except Exception as e:
    print(f"Error loading data: {e}")
finally:
    conn.close()
