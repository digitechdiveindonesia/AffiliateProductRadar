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


def save_product(product):
    try:
        with psycopg.connect(DATABASE_URL) as conn:
            with conn.cursor() as cur:

                # =========================
                # PRODUCTS
                # =========================
                cur.execute(
                    """
                    INSERT INTO products
                    (
                        product_key,
                        platform,
                        name,
                        url,
                        seller_name,
                        category
                    )
                    VALUES (%s,%s,%s,%s,%s,%s)

                    ON CONFLICT (product_key)

                    DO UPDATE SET
                        platform = EXCLUDED.platform,
                        name = EXCLUDED.name,
                        url = EXCLUDED.url,
                        seller_name = EXCLUDED.seller_name,
                        category = EXCLUDED.category,
                        updated_at = NOW();
                    """,
                    (
                        product["product_key"],
                        product["platform"],
                        product["name"],
                        product["url"],
                        product["seller_name"],
                        product["category"],
                    ),
                )

                print("✅ Product saved")

                # =========================
                # SNAPSHOTS
                # =========================
                cur.execute(
                    """
                    INSERT INTO snapshots
                    (
                        product_key,
                        price,
                        sold_count,
                        rating,
                        review_count,
                        affiliate_commission
                    )
                    VALUES (%s,%s,%s,%s,%s,%s)
                    """,
                    (
                        product["product_key"],
                        product["price"],
                        product["sold_count"],
                        product["rating"],
                        product["review_count"],
                        product["affiliate_commission"],
                    ),
                )

                print("✅ Snapshot saved")

            conn.commit()
            print("✅ Commit OK")

    except Exception as e:
        print("DATABASE ERROR:", e)
        raise