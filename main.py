from database import test_connection

def main():
    print("🚀 Affiliate Product Radar")
    print("Menghubungkan ke Supabase...")

    if test_connection():
        print("✅ Berhasil terhubung ke Supabase!")
    else:
        print("❌ Gagal terhubung ke Supabase!")

if __name__ == "__main__":
    main()
