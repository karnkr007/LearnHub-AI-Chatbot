
import streamlit as st
from uuid import uuid4

from chatbot.chat_manager import ChatManager
from chatbot.feedback_manager import FeedbackManager


# Page configuration
st.set_page_config(
    page_title="LearnHub FAQ Chatbot",
    page_icon="🤖",
    layout="wide"
)


# Create a unique ID for every visitor
if "visitor_id" not in st.session_state:
    st.session_state.visitor_id = str(uuid4())


# Initialize session-specific managers
if "chat_manager" not in st.session_state:
    st.session_state.chat_manager = ChatManager(
        session_id=st.session_state.visitor_id
    )

if "feedback_manager" not in st.session_state:
    st.session_state.feedback_manager = FeedbackManager(
        session_id=st.session_state.visitor_id
    )


manager = st.session_state.chat_manager
feedback = st.session_state.feedback_manager


# Sidebar
with st.sidebar:

    st.title("LearnHub")
    st.caption("Intelligent FAQ Assistant")

    st.success("Private visitor session")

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

    if not conversations:
        st.caption("No previous conversations.")

    for conversation_id, question in reversed(
        list(conversations.items())
    ):

        if st.button(
            question[:35],
            key=f"chat_{conversation_id}",
            width="stretch"
        ):

            if manager.select_conversation(conversation_id):
                st.rerun()

            else:
                st.error("Conversation unavailable.")

    st.divider()

    st.subheader("System Information")

    st.write("Version: 1.0")
    st.write("NLP: TF-IDF")
    st.write("Matching: Cosine Similarity")
    st.write("Database: SQLite")
    st.write("Framework: Streamlit")
    st.write("Access: Multi-user sessions")

    st.divider()

    st.caption(
        "Your history is limited to your active session. "
        "It may not survive a page reload or server restart."
    )


# Main application
st.title("🤖 LearnHub FAQ Chatbot")

st.caption(
    "Your learning support assistant | Demo platform"
)

st.caption(
    "This chatbot answers LearnHub-related FAQs. "
    "Please avoid entering sensitive personal information."
)

chat_tab, analytics_tab = st.tabs(
    ["💬 Chat", "📊 My Analytics"]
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
                f"Matching score: {confidence:.2f}"
            )

            col1, col2, col3 = st.columns([1, 1, 4])

            with col1:

                if st.button(
                    "👍",
                    key=f"helpful_{message['id']}",
                    help="Helpful response"
                ):

                    if feedback.save_feedback(
                        message["id"], "helpful"
                    ):
                        st.rerun()
                    else:
                        st.error("Unable to save feedback.")

            with col2:

                if st.button(
                    "👎",
                    key=f"negative_{message['id']}",
                    help="Not helpful"
                ):

                    if feedback.save_feedback(
                        message["id"], "not_helpful"
                    ):
                        st.rerun()
                    else:
                        st.error("Unable to save feedback.")

            with col3:

                if message["feedback"]:
                    st.caption(
                        f"Feedback: {message['feedback']}"
                    )

    user_input = st.chat_input(
        "Ask your question about LearnHub...",
        max_chars=1000
    )

    if user_input and user_input.strip():

        manager.process_message(user_input)
        st.rerun()


# Personal analytics dashboard
with analytics_tab:

    st.header("My Chatbot Analytics")

    st.caption(
        "Statistics for your current visitor session only."
    )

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

    st.subheader("My Unanswered Questions")

    unanswered = feedback.get_unanswered_questions()

    if unanswered:
        st.dataframe(
            unanswered,
            width="stretch"
        )
    else:
        st.info("No unanswered questions recorded.")

    st.divider()

    st.subheader("My Frequently Asked Questions")

    frequent = feedback.get_frequent_questions()

    if frequent:
        st.dataframe(
            frequent,
            width="stretch"
        )
    else:
        st.info("No questions recorded yet.")
