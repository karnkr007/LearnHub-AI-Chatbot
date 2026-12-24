
import json
import logging
import re

from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# =====================================================
# CONFIGURATION
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

FAQ_FILE = PROJECT_ROOT / "data" / "faq_data.json"

CONFIDENCE_THRESHOLD = 0.20


# =====================================================
# LOGGING
# =====================================================

logger = logging.getLogger(__name__)


# =====================================================
# TEXT PREPROCESSING
# =====================================================

def preprocess(text: str) -> str:
    """
    Normalize user input for text matching.
    """

    if not isinstance(text, str):
        return ""

    text = text.lower().strip()

    text = re.sub(r"[^\w\s]", " ", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# =====================================================
# FAQ MATCHER
# =====================================================

class FAQMatcher:

    def __init__(self, faq_file: Path = FAQ_FILE):

        self.faq_file = Path(faq_file)

        self.faq_data = {}

        self.patterns = []

        self.pattern_intents = []

        self.vectorizer = None

        self.pattern_vectors = None

        self.load_faq_data()

        self.build_model()


    # =================================================
    # LOAD FAQ DATA
    # =================================================

    def load_faq_data(self):

        try:

            with self.faq_file.open(
                "r",
                encoding="utf-8"
            ) as file:

                self.faq_data = json.load(file)

            if not isinstance(self.faq_data, dict):
                raise ValueError("FAQ data must be a JSON object.")

            if not self.faq_data:
                raise ValueError("FAQ database is empty.")

            for intent, data in self.faq_data.items():

                if not isinstance(data, dict):
                    raise ValueError(
                        f"Invalid FAQ entry: {intent}"
                    )

                patterns = data.get("patterns", [])

                responses = data.get("responses", [])

                if not patterns or not responses:
                    raise ValueError(
                        f"Missing patterns or responses: {intent}"
                    )

                if not all(
                    isinstance(p, str) and preprocess(p)
                    for p in patterns
                ):
                    raise ValueError(
                        f"Invalid pattern in intent: {intent}"
                    )

                if not all(
                    isinstance(r, str) and r.strip()
                    for r in responses
                ):
                    raise ValueError(
                        f"Invalid response in intent: {intent}"
                    )

            logger.info("FAQ database loaded successfully.")

        except FileNotFoundError:

            logger.error(
                "FAQ file not found: %s",
                self.faq_file
            )

            raise

        except json.JSONDecodeError:

            logger.error(
                "FAQ JSON file contains invalid syntax."
            )

            raise


    # =================================================
    # BUILD TF-IDF MODEL
    # =================================================

    def build_model(self):

        self.patterns.clear()
        self.pattern_intents.clear()

        for intent, data in self.faq_data.items():

            for pattern in data["patterns"]:

                cleaned = preprocess(pattern)

                if cleaned:

                    self.patterns.append(cleaned)

                    self.pattern_intents.append(intent)

        if not self.patterns:
            raise ValueError("No valid FAQ patterns found.")

        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True,
            strip_accents="unicode",
            stop_words="english"
        )

        self.pattern_vectors = self.vectorizer.fit_transform(
            self.patterns
        )

        logger.info(
            "TF-IDF model initialized with %d patterns.",
            len(self.patterns)
        )


    # =================================================
    # DETECT USER INTENT
    # =================================================

    def predict(self, user_input: str) -> dict:

        cleaned = preprocess(user_input)

        if not cleaned:

            return {
                "intent": None,
                "confidence": 0.0,
                "matched_pattern": None
            }

        query_vector = self.vectorizer.transform([cleaned])

        similarities = cosine_similarity(
            query_vector,
            self.pattern_vectors
        )[0]

        intent_scores = {}

        best_patterns = {}

        for index, score in enumerate(similarities):

            intent = self.pattern_intents[index]

            score = float(score)

            if score > intent_scores.get(intent, 0.0):

                intent_scores[intent] = score

                best_patterns[intent] = self.patterns[index]

        if not intent_scores:

            return {
                "intent": None,
                "confidence": 0.0,
                "matched_pattern": None
            }

        best_intent = max(
            intent_scores,
            key=intent_scores.get
        )

        best_score = intent_scores[best_intent]

        if best_score < CONFIDENCE_THRESHOLD:

            return {
                "intent": None,
                "confidence": round(best_score, 4),
                "matched_pattern": None
            }

        return {
            "intent": best_intent,
            "confidence": round(best_score, 4),
            "matched_pattern": best_patterns[best_intent]
        }


# =====================================================
# QUICK MANUAL TEST
# =====================================================

if __name__ == "__main__":

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    matcher = FAQMatcher()

    print("\nLearnHub NLP Engine")
    print("-" * 40)

    while True:

        question = input("\nEnter question (quit to exit): ")

        if question.lower().strip() in ["quit", "exit"]:
            break

        result = matcher.predict(question)

        print("\nPrediction:")

        print("Intent:", result["intent"])

        print("Confidence:", result["confidence"])

        print("Matched pattern:", result["matched_pattern"])
