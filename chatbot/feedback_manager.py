from contextlib import closing
from chatbot.database import DatabaseManager


class FeedbackManager:

    def __init__(self):
        self.database = DatabaseManager()

    def save_feedback(self, message_id, feedback):

        feedback = feedback.strip().lower()

        if feedback not in ["helpful", "not_helpful"]:
            raise ValueError("Invalid feedback value.")

        with closing(self.database.get_connection()) as conn:

            cursor = conn.execute("""
                UPDATE messages
                SET feedback = ?
                WHERE id = ?
            """, (feedback, message_id))

            conn.commit()

            return cursor.rowcount > 0

    def get_unanswered_questions(self):

        with closing(self.database.get_connection()) as conn:

            cursor = conn.execute("""
                SELECT user_question, confidence, timestamp
                FROM messages
                WHERE intent IS NULL
                ORDER BY timestamp DESC
            """)

            return [dict(row) for row in cursor.fetchall()]

    def get_frequent_questions(self):

        with closing(self.database.get_connection()) as conn:

            cursor = conn.execute("""
                SELECT user_question, COUNT(*) AS frequency
                FROM messages
                GROUP BY user_question
                ORDER BY frequency DESC
            """)

            return [dict(row) for row in cursor.fetchall()]

    def get_feedback_statistics(self):

        with closing(self.database.get_connection()) as conn:

            cursor = conn.execute("""
                SELECT
                    COUNT(*) AS total_messages,
                    COUNT(CASE WHEN feedback = 'helpful'
                        THEN 1 END) AS helpful,
                    COUNT(CASE WHEN feedback = 'not_helpful'
                        THEN 1 END) AS not_helpful,
                    COUNT(CASE WHEN feedback IS NULL
                        THEN 1 END) AS no_feedback
                FROM messages
            """)

            return dict(cursor.fetchone())


if __name__ == "__main__":

    manager = FeedbackManager()

    print("Feedback Manager initialized successfully!")

    print("\nFeedback Statistics:")
    print(manager.get_feedback_statistics())

    print("\nUnanswered Questions:")
    print(manager.get_unanswered_questions())

    print("\nFrequently Asked Questions:")
    print(manager.get_frequent_questions())