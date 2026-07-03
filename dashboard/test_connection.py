import os
import pandas as pd
import psycopg
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def get_connection():
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )


query = """
SELECT 
    ticket_id,
    title,
    status,
    priority,
    created_at
FROM tickets
ORDER BY ticket_id;
"""

try:
    with get_connection() as conn:
        df = pd.read_sql(query, conn)

    print("Connection successful!")
    print(df.head())

except Exception as e:
    print("Connection failed.")
    print(e)