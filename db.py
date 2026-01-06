import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # default XAMPP password is empty
        database="face_similarity_db"
    )

# Test connection
if __name__ == "__main__":
    try:
        conn = get_db_connection()
        print("Connected to MySQL successfully!")
        conn.close()
    except Exception as e:
        print("Error:", e)
