
import random

from chatbot.nlp_engine import FAQMatcher, preprocess


# ==========================================
# CHAT RESPONSES
# ==========================================

GREETINGS = [
    "hello",
    "hi",
    "hey",
    "hii",
    "good morning",
    "good evening",
    "namaste"
]

FAREWELLS = [
    "bye",
    "goodbye",
    "see you",
    "exit",
    "quit"
]

GREETING_RESPONSES = [
    "Hello! Welcome to LearnHub. How can I help you?",
    "Hi there! What would you like to know about LearnHub?",
    "Hey! I'm here to help. What's your question?"
]

FAREWELL_RESPONSES = [
    "Thanks for visiting LearnHub. Have a great day!",
    "Goodbye! Feel free to come back anytime.",
    "Take care! Have a wonderful day."
]

DEFAULT_RESPONSE = (
    "Sorry, I couldn't find a suitable answer. "
    "Could you try asking in another way?"
)


# ==========================================
# RESPONSE ENGINE
# ==========================================

class ResponseEngine:

    def __init__(self):

        self.matcher = FAQMatcher()

    def generate_response(self, user_input):

        cleaned = preprocess(user_input)

        # Empty input
        if not cleaned:

            return {
                "intent": None,
                "confidence": 0.0,
                "response": "Please enter a question."
            }

        # Greeting detection
        if cleaned in GREETINGS:

            return {
                "intent": "greeting",
                "confidence": 1.0,
                "response": random.choice(GREETING_RESPONSES)
            }

        # Farewell detection
        if cleaned in FAREWELLS:

            return {
                "intent": "farewell",
                "confidence": 1.0,
                "response": random.choice(FAREWELL_RESPONSES)
            }

        # NLP intent prediction
        prediction = self.matcher.predict(user_input)

        intent = prediction["intent"]
        confidence = prediction["confidence"]

        # Unknown question
        if intent is None:

            return {
                "intent": None,
                "confidence": confidence,
                "response": DEFAULT_RESPONSE
            }

        # Retrieve FAQ response
        responses = self.matcher.faq_data[intent]["responses"]

        response = responses[0]

        return {
            "intent": intent,
            "confidence": confidence,
            "response": response
        }


# ==========================================
# MANUAL TESTING
# ==========================================

if __name__ == "__main__":

    engine = ResponseEngine()

    print("\nLearnHub Customer Support")
    print("=" * 40)

    while True:

        user_input = input("\nYou: ").strip()

        if preprocess(user_input) in ["quit", "exit"]:

            print("Bot: Goodbye!")

            break

        result = engine.generate_response(user_input)

        print("\nBot:", result["response"])

        print("\nIntent:", result["intent"])

        print("Confidence:", result["confidence"])
