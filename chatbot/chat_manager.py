from uuid import uuid4

from chatbot.response_engine import ResponseEngine
from chatbot.database import DatabaseManager


class ChatManager:

    def __init__(self):
        self.response_engine = ResponseEngine()
        self.database = DatabaseManager()
        self.conversation_id = self.create_conversation()

    def create_conversation(self):
        return str(uuid4())

    def start_new_conversation(self):
        self.conversation_id = self.create_conversation()
        return self.conversation_id

    def process_message(self, user_input):

        user_input = user_input.strip()

        if not user_input:
            return {
                "response": "Please enter a question.",
                "intent": None,
                "confidence": 0.0
            }

        # Generate chatbot response
        result = self.response_engine.generate_response(
            user_input
        )

        # Save conversation in SQLite
        message_id = self.database.save_message(
            conversation_id=self.conversation_id,
            user_question=user_input,
            bot_response=result["response"],
            intent=result["intent"],
            confidence=result["confidence"]
        )

        result["message_id"] = message_id
        result["conversation_id"] = self.conversation_id

        return result

    def get_history(self, conversation_id=None):

        if conversation_id is None:
            conversation_id = self.conversation_id

        return self.database.get_conversation(
            conversation_id
        )

    def get_all_conversations(self):
        return self.database.get_all_messages()


if __name__ == "__main__":

    manager = ChatManager()

    print("=" * 45)
    print("LearnHub FAQ Chatbot")
    print("Conversation storage enabled")
    print("Type 'quit' or 'exit' to stop.")
    print("Type 'history' to view conversation.")
    print("=" * 45)

    while True:

        user_input = input("\nYou: ")

        if user_input.strip().lower() in ["quit", "exit"]:
            print("Bot: Goodbye!")
            break

        if user_input.strip().lower() == "history":

            history = manager.get_history()

            for message in history:
                print("\nYou:", message["user_question"])
                print("Bot:", message["bot_response"])

            continue

        result = manager.process_message(user_input)

        print("Bot:", result["response"])
        print("Intent:", result["intent"])
        print("Confidence:", result["confidence"])