import psycopg2

try:
    conn = psycopg2.connect(
        host="db.ucmkylyxqjrtddlwffzn.supabase.co",
        dbname="postgres",
        user="postgres",
        password="X5bb9WgxWFoRp5c6",
        port="5432",
        sslmode="require"
    )
    print("✅ Connection successful")
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)