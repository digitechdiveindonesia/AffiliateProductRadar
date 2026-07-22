import psycopg
from config import DATABASE_URL

def test_connection():
    try:
        with psycopg.connect(DATABASE_URL) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT NOW();")
                result = cur.fetchone()
                print("Waktu server:", result[0])
        return True
    except Exception as e:
        print("Error:", e)
        return False