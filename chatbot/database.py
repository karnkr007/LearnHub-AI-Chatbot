
import sqlite3
from pathlib import Path
from datetime import datetime

# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "chatbot.db"


class DatabaseManager:

    def __init__(self, session_id=None):
        self.db_path = DB_PATH
        self.session_id = session_id

        self.db_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.initialize_database()

    def get_connection(self):
        connection = sqlite3.connect(
            self.db_path,
            timeout=30
        )

        connection.row_factory = sqlite3.Row

        return connection

    def initialize_database(self):

        conn = self.get_connection()

        try:
            conn.execute("BEGIN IMMEDIATE")

            conn.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    conversation_id TEXT NOT NULL,
                    user_question TEXT NOT NULL,
                    bot_response TEXT NOT NULL,
                    intent TEXT,
                    confidence REAL,
                    timestamp TEXT NOT NULL,
                    feedback TEXT,
                    session_id TEXT
                )
            """)

            columns = [
                row["name"]
                for row in conn.execute(
                    "PRAGMA table_info(messages)"
                ).fetchall()
            ]

            # Upgrade existing database safely
            if "session_id" not in columns:
                conn.execute("""
                    ALTER TABLE messages
                    ADD COLUMN session_id TEXT
                """)

            # Improve session-based queries
            conn.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_messages_session
                ON messages(session_id)
            """)

            conn.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_messages_session_conversation
                ON messages(session_id, conversation_id)
            """)

            conn.commit()

        except Exception:
            conn.rollback()
            raise

        finally:
            conn.close()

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

        conn = self.get_connection()

        try:
            cursor = conn.execute("""
                INSERT INTO messages (
                    conversation_id,
                    user_question,
                    bot_response,
                    intent,
                    confidence,
                    timestamp,
                    session_id
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                conversation_id,
                user_question,
                bot_response,
                intent,
                confidence,
                timestamp,
                self.session_id
            ))

            conn.commit()

            return cursor.lastrowid

        finally:
            conn.close()

    def get_conversation(self, conversation_id):

        conn = self.get_connection()

        try:
            if self.session_id is None:

                cursor = conn.execute("""
                    SELECT * FROM messages
                    WHERE conversation_id = ?
                    AND session_id IS NULL
                    ORDER BY id ASC
                """, (conversation_id,))

            else:

                cursor = conn.execute("""
                    SELECT * FROM messages
                    WHERE conversation_id = ?
                    AND session_id = ?
                    ORDER BY id ASC
                """, (
                    conversation_id,
                    self.session_id
                ))

            return [
                dict(row)
                for row in cursor.fetchall()
            ]

        finally:
            conn.close()

    def get_all_messages(self):

        conn = self.get_connection()

        try:
            if self.session_id is None:

                cursor = conn.execute("""
                    SELECT * FROM messages
                    WHERE session_id IS NULL
                    ORDER BY id ASC
                """)

            else:

                cursor = conn.execute("""
                    SELECT * FROM messages
                    WHERE session_id = ?
                    ORDER BY id ASC
                """, (self.session_id,))

            return [
                dict(row)
                for row in cursor.fetchall()
            ]

        finally:
            conn.close()


if __name__ == "__main__":

    db = DatabaseManager()

    print("Database initialized successfully!")
    print("Session isolation schema ready!")
    print(f"Database location: {DB_PATH}")
