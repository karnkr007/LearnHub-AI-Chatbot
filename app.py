
import streamlit as st

from chatbot.chat_manager import ChatManager
from chatbot.feedback_manager import FeedbackManager


# Page configuration
st.set_page_config(
    page_title="LearnHub FAQ Chatbot",
    page_icon="🤖",
    layout="wide"
)


# Initialize session
if "chat_manager" not in st.session_state:
    st.session_state.chat_manager = ChatManager()

if "feedback_manager" not in st.session_state:
    st.session_state.feedback_manager = FeedbackManager()


manager = st.session_state.chat_manager
feedback = st.session_state.feedback_manager


# Sidebar
with st.sidebar:

    st.title("LearnHub")
    st.caption("Intelligent FAQ Assistant")

    if st.button("➕ New Conversation", width="stretch"):
        manager.start_new_conversation()
        st.rerun()

    st.divider()

    st.subheader("Conversation History")

    conversations = {}

    for message in manager.get_all_conversations():

        conversation_id = message["conversation_id"]

        if conversation_id not in conversations:
            conversations[conversation_id] = message["user_question"]

    for conversation_id, question in reversed(
        list(conversations.items())
    ):

        if st.button(
            question[:35],
            key=f"chat_{conversation_id}",
            width="stretch"
        ):
            manager.conversation_id = conversation_id
            st.rerun()

    st.divider()

    st.subheader("System Information")

    st.write("NLP: TF-IDF")
    st.write("Matching: Cosine Similarity")
    st.write("Database: SQLite")
    st.write("Framework: Streamlit")


# Main application
st.title("🤖 LearnHub FAQ Chatbot")

st.caption(
    "Your learning support assistant | Demo platform"
)

chat_tab, analytics_tab = st.tabs(
    ["💬 Chat", "📊 Analytics"]
)


# Chat interface
with chat_tab:

    history = manager.get_history()

    if not history:

        with st.chat_message("assistant"):
            st.write(
                "Hello! Welcome to LearnHub. "
                "How can I help you today?"
            )

    for message in history:

        with st.chat_message("user"):
            st.write(message["user_question"])

        with st.chat_message("assistant"):

            st.write(message["bot_response"])

            intent = message["intent"] or "Unknown"
            confidence = message["confidence"] or 0.0

            st.caption(
                f"Intent: {intent} | "
                f"Confidence: {confidence:.2f}"
            )

            col1, col2, col3 = st.columns([1, 1, 4])

            with col1:

                if st.button(
                    "👍",
                    key=f"helpful_{message['id']}",
                    help="Helpful response"
                ):
                    feedback.save_feedback(
                        message["id"], "helpful"
                    )
                    st.rerun()

            with col2:

                if st.button(
                    "👎",
                    key=f"negative_{message['id']}",
                    help="Not helpful"
                ):
                    feedback.save_feedback(
                        message["id"], "not_helpful"
                    )
                    st.rerun()

            with col3:

                if message["feedback"]:
                    st.caption(
                        f"Feedback: {message['feedback']}"
                    )

    user_input = st.chat_input(
        "Ask your question about LearnHub..."
    )

    if user_input and user_input.strip():

        manager.process_message(user_input)
        st.rerun()


# Analytics dashboard
with analytics_tab:

    st.header("Chatbot Analytics")

    stats = feedback.get_feedback_statistics()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Messages",
        stats["total_messages"]
    )

    col2.metric(
        "Helpful",
        stats["helpful"]
    )

    col3.metric(
        "Not Helpful",
        stats["not_helpful"]
    )

    col4.metric(
        "No Feedback",
        stats["no_feedback"]
    )

    st.divider()

    st.subheader("Unanswered Questions")

    unanswered = feedback.get_unanswered_questions()

    if unanswered:
        st.dataframe(
            unanswered,
            width="stretch"
        )
    else:
        st.info("No unanswered questions recorded.")

    st.divider()

    st.subheader("Frequently Asked Questions")

    frequent = feedback.get_frequent_questions()

    if frequent:
        st.dataframe(
            frequent,
            width="stretch"
        )
    else:
        st.info("No questions recorded yet.")
