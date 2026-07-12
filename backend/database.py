import sqlite3

conn = sqlite3.connect("para_ai.db", check_same_thread=False)

cursor = conn.cursor()
def create_chat(chat_id, title="New Chat"):
    
    cursor.execute(
        """
        INSERT OR IGNORE INTO chats(chat_id, title)
        VALUES(?, ?)
        """,
        (chat_id, title)
    )

    conn.commit()
cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    chat_id TEXT,
    role TEXT,
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS chats(
    chat_id TEXT PRIMARY KEY,
    title TEXT
)
""")

conn.commit()

conn.commit()
def save_message(chat_id, role, message):
     cursor.execute(
        "INSERT INTO chat_history(chat_id, role, message) VALUES(?,?,?)",
        (chat_id, role, message)
    )
     conn.commit()
    
def load_messages(chat_id):
    cursor.execute(
        """
        SELECT role, message
        FROM chat_history
        WHERE chat_id=?
        ORDER BY id
        """,
        (chat_id,)
    )
    return cursor.fetchall()

def update_chat_title(chat_id, title):
    cursor.execute("""
        UPDATE chats
        SET title = ?
        WHERE chat_id = ?
    """, (title, chat_id))

    conn.commit()


def get_chat_ids():
    cursor.execute("""
        SELECT chat_id, title
        FROM chats
        ORDER BY rowid DESC
    """)

    return cursor.fetchall()
def delete_chat(chat_id):
    
    cursor.execute(
        """
        DELETE FROM chat_history
        WHERE chat_id = ?
        """,
        (chat_id,)
    )

    cursor.execute(
        """
        DELETE FROM chats
        WHERE chat_id = ?
        """,
        (chat_id,)
    )

    conn.commit()