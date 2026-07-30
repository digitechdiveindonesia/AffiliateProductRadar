import psycopg
from config import DATABASE_URL

conn = psycopg.connect(DATABASE_URL)
cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM products")
print("COUNT =", cur.fetchone()[0])

cur.execute("SELECT product_key FROM products")
print(cur.fetchall())

cur.close()
conn.close()