import mysql.connector
from mysql.connector import errorcode
from transform_books import transform_data

def load_to_mysql(df):
    # MySQL connection configuration
    config = {
        'user': 'root',             # replace with your MySQL username
        'password': 'sqlR00tP@ss', # replace with your MySQL password
         'host': '127.0.0.1',
        'port': 3306,       # or your server host
        'database': 'book_pipeline'
    }

    conn = None
    cursor = None

    try:
        # Connect to MySQL
        conn = mysql.connector.connect(**config)
        cursor = conn.cursor()

        # Create table if not exists
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255),
                author VARCHAR(255),
                year INT
            )
        """)

        # Insert data into table
        for index, row in df.iterrows():
            cursor.execute("""
                INSERT INTO books (title, author, year)
                VALUES (%s, %s, %s)
            """, (row['title'], row['author'], row['year']))

        # Commit and close
        conn.commit()
        print(f"{cursor.rowcount} rows inserted successfully.")

    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Something is wrong with your username or password")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("Database does not exist")
        else:
            print(err)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

if __name__ == "__main__":
    df = transform_data()
    print("Loading the following data to MySQL:")
    print(df)
    load_to_mysql(df)