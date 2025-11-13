from database.database_conn import get_connection
import sqlite3

conn = get_connection()
cursor = conn.cursor()

##################### Create Table ###############################3

# conn.execute('''CREATE TABLE users (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     login TEXT UNIQUE NOT NULL,
#     password_hash TEXT NOT NULL,
#     first_name TEXT NOT NULL,
#     last_name TEXT NOT NULL,
#     email TEXT UNIQUE,
#     created_at TEXT NOT NULL,
#     updated_at TEXT
# );
# ''')
#
# conn.close()

###################### DELETE TABLE #########################


# conn = get_connection()
#
# conn.execute('''DROP table users
# ''')
#
# conn.close()


###################### SELCET ALL USERS #########################

def get_all_user():
    cursor.execute('''
    SELECT * FROM users
    ''')
    rows = cursor.fetchall()
    for row in rows:
        print(row)


get_all_user()