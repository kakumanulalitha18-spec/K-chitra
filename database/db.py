import sqlite3


DB_NAME = "diary.db"


def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():

    print("Database creation started...")

    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS diary_entries(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT NOT NULL,
        date TEXT NOT NULL,
        entry TEXT NOT NULL,
        sentiment TEXT,
        emotion TEXT
    )
    """)

    conn.commit()
    conn.close()


# -------------------------
# USER FUNCTIONS
# -------------------------

def register_user(username, password):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users(username,password)
            VALUES (?,?)
            """,
            (username, password)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def get_user(username):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE username = ?
        """,
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    return user


# -------------------------
# DIARY FUNCTIONS
# -------------------------

def add_entry(
    user,
    date,
    entry,
    sentiment,
    emotion
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO diary_entries
        (user,date,entry,sentiment,emotion)
        VALUES (?,?,?,?,?)
        """,
        (
            user,
            date,
            entry,
            sentiment,
            emotion
        )
    )

    conn.commit()
    conn.close()


def get_entries(user):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM diary_entries
        WHERE user = ?
        ORDER BY id DESC
        """,
        (user,)
    )

    entries = cursor.fetchall()

    conn.close()

    return entries


def delete_entry(entry_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM diary_entries
        WHERE id = ?
        """,
        (entry_id,)
    )

    conn.commit()
    conn.close()