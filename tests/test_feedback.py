
import pytest

import chatbot.database as database

from chatbot.feedback_manager import FeedbackManager


@pytest.fixture
def manager(tmp_path, monkeypatch):

    test_db_path = tmp_path / "test_feedback.db"

    monkeypatch.setattr(database, "DB_PATH", test_db_path)

    return FeedbackManager()


def test_save_helpful_feedback(manager):

    message_id = manager.database.save_message(
        "conv_001", "price", "Free plan", "pricing", 0.95
    )

    assert manager.save_feedback(message_id, "helpful") is True

    message = manager.database.get_all_messages()[0]

    assert message["feedback"] == "helpful"


def test_save_not_helpful_feedback(manager):

    message_id = manager.database.save_message(
        "conv_001", "price", "Free plan", "pricing", 0.95
    )

    assert manager.save_feedback(
        message_id, "not_helpful"
    ) is True

    message = manager.database.get_all_messages()[0]

    assert message["feedback"] == "not_helpful"


def test_invalid_feedback(manager):

    with pytest.raises(ValueError):
        manager.save_feedback(1, "invalid")


def test_invalid_message_id(manager):

    assert manager.save_feedback(999, "helpful") is False


def test_feedback_normalization(manager):

    message_id = manager.database.save_message(
        "conv_001", "Hi", "Hello"
    )

    assert manager.save_feedback(
        message_id, "  HELPFUL  "
    ) is True

    message = manager.database.get_all_messages()[0]

    assert message["feedback"] == "helpful"


def test_update_feedback(manager):

    message_id = manager.database.save_message(
        "conv_001", "Hi", "Hello"
    )

    manager.save_feedback(message_id, "helpful")
    manager.save_feedback(message_id, "not_helpful")

    message = manager.database.get_all_messages()[0]

    assert message["feedback"] == "not_helpful"


def test_unanswered_questions(manager):

    manager.database.save_message(
        "conv_001", "price", "Free plan", "pricing", 0.95
    )

    manager.database.save_message(
        "conv_001", "Unknown question", "Sorry", None, 0.0
    )

    questions = manager.get_unanswered_questions()

    assert len(questions) == 1
    assert questions[0]["user_question"] == "Unknown question"


def test_empty_unanswered_questions(manager):

    assert manager.get_unanswered_questions() == []


def test_frequent_questions(manager):

    manager.database.save_message(
        "conv_001", "price", "Free plan"
    )

    manager.database.save_message(
        "conv_002", "price", "Free plan"
    )

    manager.database.save_message(
        "conv_003", "refund", "Refund policy"
    )

    questions = manager.get_frequent_questions()

    assert questions[0]["user_question"] == "price"
    assert questions[0]["frequency"] == 2


def test_empty_frequent_questions(manager):

    assert manager.get_frequent_questions() == []


def test_feedback_statistics(manager):

    id1 = manager.database.save_message(
        "conv_001", "price", "Free plan"
    )

    id2 = manager.database.save_message(
        "conv_001", "refund", "Refund policy"
    )

    manager.database.save_message(
        "conv_001", "Hi", "Hello"
    )

    manager.save_feedback(id1, "helpful")
    manager.save_feedback(id2, "not_helpful")

    stats = manager.get_feedback_statistics()

    assert stats["total_messages"] == 3
    assert stats["helpful"] == 1
    assert stats["not_helpful"] == 1
    assert stats["no_feedback"] == 1


def test_empty_feedback_statistics(manager):

    stats = manager.get_feedback_statistics()

    assert stats["total_messages"] == 0
    assert stats["helpful"] == 0
    assert stats["not_helpful"] == 0
    assert stats["no_feedback"] == 0
