
import pytest

from chatbot import database
from chatbot.chat_manager import ChatManager
from chatbot.feedback_manager import FeedbackManager


@pytest.fixture
def users(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test_isolation.db"
    )

    user_a = ChatManager(session_id="user_a")
    user_b = ChatManager(session_id="user_b")

    feedback_a = FeedbackManager(session_id="user_a")
    feedback_b = FeedbackManager(session_id="user_b")

    return user_a, user_b, feedback_a, feedback_b


def test_separate_session_ids(users):
    user_a, user_b, _, _ = users

    assert user_a.session_id != user_b.session_id


def test_conversation_history_isolation(users):
    user_a, user_b, _, _ = users

    user_a.process_message("price")
    user_b.process_message("certificate")

    history_a = user_a.get_history()
    history_b = user_b.get_history()

    assert len(history_a) == 1
    assert len(history_b) == 1

    assert history_a[0]["user_question"] == "price"
    assert history_b[0]["user_question"] == "certificate"


def test_cross_session_history_access(users):
    user_a, user_b, _, _ = users

    user_a.process_message("price")

    assert user_b.get_history(
        user_a.conversation_id
    ) == []


def test_all_conversations_isolation(users):
    user_a, user_b, _, _ = users

    user_a.process_message("price")
    user_a.start_new_conversation()
    user_a.process_message("refund")

    user_b.process_message("certificate")

    assert len(user_a.get_all_conversations()) == 2
    assert len(user_b.get_all_conversations()) == 1


def test_cross_session_conversation_selection(users):
    user_a, user_b, _, _ = users

    user_a.process_message("price")

    original_id = user_b.conversation_id

    assert user_b.select_conversation(
        user_a.conversation_id
    ) is False

    assert user_b.conversation_id == original_id


def test_feedback_isolation(users):
    user_a, user_b, feedback_a, feedback_b = users

    result_a = user_a.process_message("price")
    result_b = user_b.process_message("certificate")

    assert feedback_a.save_feedback(
        result_a["message_id"], "helpful"
    ) is True

    assert feedback_b.save_feedback(
        result_b["message_id"], "not_helpful"
    ) is True

    assert user_a.get_history()[0]["feedback"] == "helpful"
    assert user_b.get_history()[0]["feedback"] == "not_helpful"


def test_cross_session_feedback_rejected(users):
    user_a, _, _, feedback_b = users

    result = user_a.process_message("price")

    assert feedback_b.save_feedback(
        result["message_id"], "helpful"
    ) is False

    assert user_a.get_history()[0]["feedback"] is None


def test_analytics_isolation(users):
    user_a, user_b, feedback_a, feedback_b = users

    result_a = user_a.process_message("price")
    user_a.process_message("refund")

    result_b = user_b.process_message("certificate")

    feedback_a.save_feedback(
        result_a["message_id"], "helpful"
    )

    feedback_b.save_feedback(
        result_b["message_id"], "not_helpful"
    )

    stats_a = feedback_a.get_feedback_statistics()
    stats_b = feedback_b.get_feedback_statistics()

    assert stats_a["total_messages"] == 2
    assert stats_a["helpful"] == 1
    assert stats_a["not_helpful"] == 0
    assert stats_a["no_feedback"] == 1

    assert stats_b["total_messages"] == 1
    assert stats_b["helpful"] == 0
    assert stats_b["not_helpful"] == 1
    assert stats_b["no_feedback"] == 0


def test_frequent_questions_isolation(users):
    user_a, user_b, feedback_a, feedback_b = users

    user_a.process_message("price")
    user_a.process_message("price")

    user_b.process_message("certificate")

    questions_a = feedback_a.get_frequent_questions()
    questions_b = feedback_b.get_frequent_questions()

    assert len(questions_a) == 1
    assert len(questions_b) == 1

    assert questions_a[0]["user_question"] == "price"
    assert questions_b[0]["user_question"] == "certificate"


def test_unanswered_questions_isolation(users):
    user_a, user_b, feedback_a, feedback_b = users

    user_a.process_message("xyzabc123")
    user_b.process_message("qwerty987")

    unanswered_a = feedback_a.get_unanswered_questions()
    unanswered_b = feedback_b.get_unanswered_questions()

    assert len(unanswered_a) == 1
    assert len(unanswered_b) == 1

    assert unanswered_a[0]["user_question"] == "xyzabc123"
    assert unanswered_b[0]["user_question"] == "qwerty987"
