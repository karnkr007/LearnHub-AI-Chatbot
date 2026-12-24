
import pytest

from chatbot.response_engine import ResponseEngine


@pytest.fixture(scope="module")
def engine():
    return ResponseEngine()


def test_greeting(engine):
    result = engine.generate_response("Hi")

    assert result["response"]
    assert result["intent"] == "greeting"


def test_pricing(engine):
    result = engine.generate_response("price")

    assert result["intent"] == "pricing"
    assert result["confidence"] >= 0.20


def test_refund(engine):
    result = engine.generate_response("refund")

    assert result["intent"] == "refund"


def test_unknown_question(engine):
    result = engine.generate_response(
        "What is the capital of India?"
    )

    assert result["intent"] is None


def test_empty_input(engine):
    result = engine.generate_response("")

    assert result["response"]
    assert result["intent"] is None


def test_response_structure(engine):
    result = engine.generate_response("price")

    assert "response" in result
    assert "intent" in result
    assert "confidence" in result


def test_confidence_range(engine):
    result = engine.generate_response("price")

    assert 0.0 <= result["confidence"] <= 1.0
