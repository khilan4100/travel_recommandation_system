import sqlite3
import pandas as pd
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'frontend', 'prisma', 'dev.db')

print(f"DB Path: {DB_PATH}")
print(f"DB exists: {os.path.exists(DB_PATH)}")

try:
    conn = sqlite3.connect(DB_PATH)
    print("Connected successfully")
    
    # Check tables
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    print(f"Tables: {tables}")
    
    if ('Destination',) in tables:
        df = pd.read_sql_query("SELECT * FROM Destination", conn)
        print(f"Destination rows: {len(df)}")
        print(f"Columns: {df.columns.tolist()}")
        print(df.head())
    else:
        print("No Destination table!")
        
    conn.close()
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()