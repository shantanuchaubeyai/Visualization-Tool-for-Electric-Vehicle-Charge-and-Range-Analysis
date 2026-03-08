import sqlite3
import pandas as pd

DB_NAME = 'ev_database.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def get_table_data(table_name):
    conn = get_db_connection()
    try:
        query = f"SELECT * FROM {table_name}"
        df = pd.read_sql_query(query, conn)
    except Exception as e:
        print(f"Error reading {table_name}: {e}")
        df = pd.DataFrame()
    finally:
        conn.close()
    return df

def get_summary_stats():
    stats = {
        'total_indian_evs': 0,
        'total_global_models': 0,
        'total_charging_stations': 0,
        'cheapest_evs_listed': 0
    }
    
    conn = get_db_connection()
    try:
        # Get row counts
        stats['total_indian_evs'] = pd.read_sql("SELECT COUNT(*) as c FROM ev_india", conn)['c'].iloc[0]
        stats['total_global_models'] = pd.read_sql("SELECT COUNT(*) as c FROM ev_models", conn)['c'].iloc[0]
        stats['total_charging_stations'] = pd.read_sql("SELECT COUNT(*) as c FROM charging_stations", conn)['c'].iloc[0]
        stats['cheapest_evs_listed'] = pd.read_sql("SELECT COUNT(*) as c FROM cheap_cars", conn)['c'].iloc[0]
    except Exception as e:
        print(f"Error getting stats: {e}")
    finally:
        conn.close()
        
    return stats
