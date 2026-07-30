import psycopg
from config import DATABASE_URL

conn = psycopg.connect(DATABASE_URL)

cur = conn.cursor()

cur.execute("""
INSERT INTO products
(product_key, platform, name, url)
VALUES
('TEST999', 'Shopee', 'Test', 'https://example.com');
""")

conn.commit()

cur.close()
conn.close()

print("DONE")