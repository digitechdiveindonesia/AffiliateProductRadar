from collector import get_products
from database import save_product


def import_products():
    products = get_products()

    print("=" * 40)
    print("Affiliate Product Radar")
    print("=" * 40)

    for p in products:
        save_product(p)

        print(f"✅ {p['name']} disimpan")