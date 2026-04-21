import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345678",
        database="studentdb"
    )
    if conn.is_connected():
        print("✅ Connection successful!")
    else:
        print("❌ Connection failed!")

except Exception as e:
    print(f"❌ Error: {e}")