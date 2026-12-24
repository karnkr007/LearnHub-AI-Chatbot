import sqlite3
from pathlib import Path
from datetime import datetime

# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "chatbot.db"


class DatabaseManager:

    def __init__(self):
        self.db_path = DB_PATH
        self.initialize_database()

    def get_connection(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize_database(self):
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    conversation_id TEXT NOT NULL,
                    user_question TEXT NOT NULL,
                    bot_response TEXT NOT NULL,
                    intent TEXT,
                    confidence REAL,
                    timestamp TEXT NOT NULL,
                    feedback TEXT
                )
            """)
            conn.commit()

    def save_message(
        self,
        conversation_id,
        user_question,
        bot_response,
        intent=None,
        confidence=0.0
    ):
        timestamp = datetime.now().isoformat(
            timespec="seconds"
        )

        with self.get_connection() as conn:
            cursor = conn.execute("""
                INSERT INTO messages (
                    conversation_id,
                    user_question,
                    bot_response,
                    intent,
                    confidence,
                    timestamp
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                conversation_id,
                user_question,
                bot_response,
                intent,
                confidence,
                timestamp
            ))

            conn.commit()
            return cursor.lastrowid

    def get_conversation(self, conversation_id):
        with self.get_connection() as conn:
            cursor = conn.execute("""
                SELECT * FROM messages
                WHERE conversation_id = ?
                ORDER BY id ASC
            """, (conversation_id,))

            return [dict(row) for row in cursor.fetchall()]

    def get_all_messages(self):
        with self.get_connection() as conn:
            cursor = conn.execute("""
                SELECT * FROM messages
                ORDER BY id ASC
            """)

            return [dict(row) for row in cursor.fetchall()]


if __name__ == "__main__":
    db = DatabaseManager()

    print("Database initialized successfully!")
    print(f"Database location: {DB_PATH}")