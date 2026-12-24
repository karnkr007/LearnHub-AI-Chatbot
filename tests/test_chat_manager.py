
import pytest

from uuid import UUID

import chatbot.database as database

from chatbot.chat_manager import ChatManager


@pytest.fixture
def manager(tmp_path, monkeypatch):

    test_db_path = tmp_path / "test_chat.db"

    monkeypatch.setattr(database, "DB_PATH", test_db_path)

    return ChatManager()


def test_manager_initialized(manager):

    assert manager.response_engine is not None
    assert manager.database is not None
    assert manager.conversation_id is not None


def test_valid_conversation_id(manager):

    conversation_id = manager.conversation_id

    assert str(UUID(conversation_id)) == conversation_id


def test_unique_conversation_ids(manager):

    id1 = manager.create_conversation()
    id2 = manager.create_conversation()

    assert id1 != id2


def test_start_new_conversation(manager):

    old_id = manager.conversation_id

    new_id = manager.start_new_conversation()

    assert old_id != new_id
    assert manager.conversation_id == new_id


def test_process_greeting(manager):

    result = manager.process_message("Hi")

    assert result["intent"] == "greeting"
    assert result["response"]


def test_process_pricing(manager):

    result = manager.process_message("price")

    assert result["intent"] == "pricing"
    assert result["confidence"] >= 0.20


def test_process_unknown_question(manager):

    result = manager.process_message(
        "What is the capital of India?"
    )

    assert result["intent"] is None
    assert result["response"]


def test_empty_input(manager):

    result = manager.process_message("")

    assert result["response"] == "Please enter a question."
    assert result["intent"] is None
    assert result["confidence"] == 0.0
    assert manager.get_history() == []


def test_whitespace_input(manager):

    result = manager.process_message("   ")

    assert result["intent"] is None
    assert manager.get_history() == []


def test_message_saved(manager):

    result = manager.process_message("price")

    history = manager.get_history()

    assert len(history) == 1
    assert history[0]["user_question"] == "price"
    assert history[0]["id"] == result["message_id"]


def test_response_metadata(manager):

    result = manager.process_message("price")

    assert "message_id" in result
    assert "conversation_id" in result
    assert result["conversation_id"] == manager.conversation_id


def test_multiple_messages(manager):

    manager.process_message("Hi")
    manager.process_message("price")
    manager.process_message("refund")

    history = manager.get_history()

    assert len(history) == 3
    assert history[0]["user_question"] == "Hi"
    assert history[1]["user_question"] == "price"
    assert history[2]["user_question"] == "refund"


def test_conversation_isolation(manager):

    manager.process_message("price")

    old_id = manager.conversation_id

    manager.start_new_conversation()
    manager.process_message("refund")

    old_history = manager.get_history(old_id)
    new_history = manager.get_history()

    assert len(old_history) == 1
    assert len(new_history) == 1

    assert old_history[0]["user_question"] == "price"
    assert new_history[0]["user_question"] == "refund"


def test_get_all_conversations(manager):

    manager.process_message("price")

    manager.start_new_conversation()

    manager.process_message("refund")

    messages = manager.get_all_conversations()

    assert len(messages) == 2


def test_unknown_conversation_history(manager):

    assert manager.get_history("invalid_id") == []


def test_input_normalization(manager):

    manager.process_message("   price   ")

    history = manager.get_history()

    assert history[0]["user_question"] == "price"
