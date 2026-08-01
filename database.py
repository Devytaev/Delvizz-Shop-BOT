import sqlite3


def create_table():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        username TEXT PRIMARY KEY,
        user_id INTEGER
    )
    """)

    conn.commit()
    conn.close()



def save_user(username, user_id):

    if not username:
        username = "None"

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT OR REPLACE INTO users(username, user_id)
        VALUES (?, ?)
        """,
        (username, user_id)
    )

    conn.commit()
    conn.close()



def get_user_by_username(username):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM users WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]

    return None