
import pytest

from chatbot.nlp_engine import FAQMatcher, preprocess


@pytest.fixture(scope="module")
def matcher():
    return FAQMatcher()


def test_lowercase():
    assert preprocess("HELLO WORLD") == "hello world"


def test_remove_punctuation():
    assert preprocess("Hello, World!") == "hello world"


def test_remove_extra_spaces():
    assert preprocess("  hello    world  ") == "hello world"


def test_empty_text():
    assert preprocess("") == ""


def test_invalid_input():
    assert preprocess(None) == ""


def test_punctuation_only():
    assert preprocess("!!!???") == ""


def test_faq_data_loaded(matcher):
    assert len(matcher.faq_data) > 0


def test_model_initialized(matcher):
    assert matcher.vectorizer is not None
    assert matcher.pattern_vectors is not None


def test_pricing_prediction(matcher):
    result = matcher.predict("price")

    assert result["intent"] == "pricing"


def test_refund_prediction(matcher):
    result = matcher.predict("refund")

    assert result["intent"] == "refund"


def test_unknown_prediction(matcher):
    result = matcher.predict("What is the capital of India?")

    assert result["intent"] is None


def test_empty_prediction(matcher):
    result = matcher.predict("")

    assert result["intent"] is None
    assert result["confidence"] == 0.0


def test_confidence_range(matcher):
    result = matcher.predict("price")

    assert 0.0 <= result["confidence"] <= 1.0


def test_matched_pattern(matcher):
    result = matcher.predict("price")

    assert result["matched_pattern"] is not None


def test_stop_words(matcher):
    result = matcher.predict("what is the")

    assert result["intent"] is None
    assert result["confidence"] == 0.0
