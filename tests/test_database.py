
import pytest

import chatbot.database as database

from chatbot.database import DatabaseManager


@pytest.fixture
def db(tmp_path, monkeypatch):

    test_db_path = tmp_path / "test_chatbot.db"

    monkeypatch.setattr(database, "DB_PATH", test_db_path)

    return DatabaseManager()


def test_database_created(db):
    assert db.db_path.exists()


def test_empty_database(db):
    assert db.get_all_messages() == []


def test_save_message(db):

    message_id = db.save_message(
        "conv_001",
        "What is the price?",
        "Basic plan is free.",
        "pricing",
        0.95
    )

    assert message_id == 1


def test_get_conversation(db):

    db.save_message(
        "conv_001",
        "price",
        "Basic plan is free.",
        "pricing",
        0.95
    )

    history = db.get_conversation("conv_001")

    assert len(history) == 1
    assert history[0]["user_question"] == "price"
    assert history[0]["intent"] == "pricing"
    assert history[0]["confidence"] == 0.95


def test_multiple_messages(db):

    db.save_message("conv_001", "Hi", "Hello")
    db.save_message("conv_001", "price", "Free plan")

    history = db.get_conversation("conv_001")

    assert len(history) == 2
    assert history[0]["user_question"] == "Hi"
    assert history[1]["user_question"] == "price"


def test_conversation_isolation(db):

    db.save_message("conv_001", "price", "Free plan")
    db.save_message("conv_002", "refund", "Refund policy")

    assert len(db.get_conversation("conv_001")) == 1
    assert len(db.get_conversation("conv_002")) == 1


def test_unknown_conversation(db):

    assert db.get_conversation("invalid_id") == []


def test_get_all_messages(db):

    db.save_message("conv_001", "Hi", "Hello")
    db.save_message("conv_002", "price", "Free plan")

    assert len(db.get_all_messages()) == 2


def test_default_values(db):

    db.save_message("conv_001", "Unknown", "Sorry")

    message = db.get_all_messages()[0]

    assert message["intent"] is None
    assert message["confidence"] == 0.0
    assert message["feedback"] is None


def test_timestamp(db):

    db.save_message("conv_001", "Hi", "Hello")

    message = db.get_all_messages()[0]

    assert message["timestamp"]


def test_database_persistence(db):

    db.save_message("conv_001", "Hi", "Hello")

    reopened_db = DatabaseManager()

    assert len(reopened_db.get_all_messages()) == 1


def test_special_characters(db):

    question = "What's the course fee?"

    db.save_message("conv_001", question, "Free plan")

    history = db.get_conversation("conv_001")

    assert history[0]["user_question"] == question
