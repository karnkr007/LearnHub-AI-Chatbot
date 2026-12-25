
# LearnHub FAQ Chatbot — V1.0

![Python](https://img.shields.io/badge/Python-3.14.5-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Database](https://img.shields.io/badge/Database-SQLite-blue)
![Tests](https://img.shields.io/badge/Tests-72%20Passed-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0-purple)

## Project Overview

LearnHub is an NLP-based FAQ chatbot designed to automate common customer support queries for a fictional online learning platform.

The application uses TF-IDF vectorization and cosine similarity to identify relevant FAQ responses. It includes conversation management, SQLite storage, visitor session isolation, user feedback and personalized analytics.

The project was developed to explore practical applications of Natural Language Processing, modular software architecture, database management, automated testing and web application development.

## Features

- Natural language question processing
- TF-IDF-based FAQ matching
- Cosine similarity scoring
- Automatic intent identification
- Greeting and fallback responses
- SQLite-based conversation storage
- Multiple independent visitor sessions
- Unique visitor and conversation identifiers
- Session-specific conversation history
- Multiple conversations within a visitor session
- Helpful and not-helpful feedback
- Personalized analytics dashboard
- Frequently asked question tracking
- Unanswered question tracking
- Application-level session isolation
- Interactive Streamlit interface
- 72 automated tests

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Scikit-learn | TF-IDF and cosine similarity |
| Streamlit | Interactive web interface |
| SQLite | Conversation and feedback storage |
| Pandas | Analytics and tabular data |
| JSON | FAQ knowledge base |
| Pytest | Automated testing |
| UUID | Visitor and conversation identification |
| Git | Version control |
| GitHub | Source code repository |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> S[Visitor Session ID]
    S --> C[Chat Manager]
    S --> I[Feedback Manager]
    C --> D[Response Engine]
    D --> E[NLP Engine]
    E --> F[FAQ Knowledge Base]
    E --> G[TF-IDF and Cosine Similarity]
    G --> D
    D --> C
    C --> H[SQLite Database]
    C --> B
    I --> H
    H --> J[Session-Specific Analytics]
    J --> B
```

## How It Works

1. A visitor opens the Streamlit application.
2. A unique visitor session identifier is generated.
3. The user enters a question.
4. The chat manager validates the input.
5. The NLP engine preprocesses the question.
6. TF-IDF converts the question into a numerical vector.
7. Cosine similarity compares the question with existing FAQ patterns.
8. The best matching intent is selected.
9. A fallback response is returned when the matching score is below the configured threshold.
10. The conversation is stored in SQLite with its session and conversation identifiers.
11. Users can provide feedback on chatbot responses.
12. Conversation and feedback statistics are displayed in a session-specific analytics dashboard.

## Algorithms

### TF-IDF

Term Frequency-Inverse Document Frequency converts text into numerical vectors based on the importance of words across a collection of documents.

The chatbot uses TF-IDF to represent FAQ patterns and incoming user questions.

Text preprocessing includes English stop-word removal to reduce irrelevant matches caused by common words.

### Cosine Similarity

Cosine similarity measures the similarity between two vectors.

Formula:

Cosine Similarity = (A · B) / (||A|| × ||B||)

The chatbot selects the FAQ pattern with the highest similarity score.

The current matching threshold is 0.20.

This is a configurable experimental threshold, not a validated accuracy guarantee. The similarity score represents text matching strength rather than a calibrated probability.

## Supported FAQ Categories

| Category | Example Question |
|---|---|
| Pricing | How much does it cost? |
| Refund | Can I get my money back? |
| Courses | What courses are available? |
| Certificates | Can I get a certificate? |
| Login | How do I reset my password? |
| Support | How can I contact support? |
| Mobile | Is there an Android app? |
| Offline Learning | Can I download videos? |
| Duration | How long is the course? |
| Language | Are Hindi courses available? |

All educational services, pricing and commercial policies are fictional demonstration data.

## Multi-User Session Management

LearnHub V1.0 supports independent visitor sessions through Streamlit session state and UUID-based identifiers.

Each visitor session maintains its own:

- Conversation history
- Conversation identifiers
- Feedback records
- Frequently asked questions
- Unanswered questions
- Analytics statistics

Database queries are scoped using visitor session identifiers.

The application rejects attempts through its session-scoped methods to retrieve or modify another visitor session's conversation and feedback records.

This provides application-level session isolation. It is not a replacement for authenticated user accounts or comprehensive security controls.

## Project Structure

```text
FAQ-Chatbot/
│
├── chatbot/
│   ├── __init__.py
│   ├── nlp_engine.py
│   ├── response_engine.py
│   ├── database.py
│   ├── chat_manager.py
│   └── feedback_manager.py
│
├── data/
│   └── faq_data.json
│
├── tests/
│   ├── test_nlp.py
│   ├── test_responses.py
│   ├── test_database.py
│   ├── test_feedback.py
│   ├── test_chat_manager.py
│   └── test_session_isolation.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

The SQLite database is automatically created during application initialization and is excluded from version control.

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/karnkr007/LearnHub-AI-Chatbot.git
```

### 2. Open the Project Directory

```bash
cd LearnHub-AI-Chatbot
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

The default Streamlit address is:

```text
http://localhost:8501
```

### Run the Command-Line Chatbot

```bash
python -m chatbot.chat_manager
```

### Run Automated Tests

```bash
python -m pytest tests/ -v
```

## Testing Results

| Module | Tests | Passed |
|---|---:|---:|
| NLP Engine | 15 | 15 |
| Response Engine | 7 | 7 |
| Database Manager | 12 | 12 |
| Feedback Manager | 12 | 12 |
| Chat Manager | 16 | 16 |
| Session Isolation | 10 | 10 |
| Total | 72 | 72 |

All 72 automated tests passed in the final combined local test run, as reported during development.

The application was developed and tested on Windows using Python 3.14.5.

### Testing Coverage

- Text preprocessing
- FAQ intent matching
- Greeting responses
- Unknown question handling
- Empty input handling
- Database operations
- Conversation management
- Feedback validation
- Session-specific conversation retrieval
- Cross-session access rejection
- Cross-session feedback rejection
- Personalized analytics isolation

Five additional manual multi-user verification checks were completed during development using separate browser sessions.

The automated test pass rate does not represent overall chatbot prediction accuracy, comprehensive security validation or concurrent-user load capacity.

## Analytics Dashboard

The personalized analytics dashboard provides:

- Total messages
- Helpful responses
- Not-helpful responses
- Messages without feedback
- Frequently asked questions
- Unanswered questions

These insights can help identify gaps in the FAQ knowledge base and improve future chatbot responses.

## Privacy and Data Storage

- Conversation and feedback records are stored in SQLite.
- Visitor sessions are identified using randomly generated UUIDs.
- Conversation history and analytics are scoped to the current visitor session.
- Refreshing or reconnecting to the application may reset access to the current session history.
- Previous conversation records may remain in the database after a session ends.
- Cloud-hosted SQLite storage may be temporary and can be lost during application restarts or redeployments.
- Authentication and permanent user accounts are not implemented.
- Users should not enter passwords, financial details or other sensitive personal information.

## Limitations

- The chatbot is limited to its predefined FAQ knowledge base.
- TF-IDF relies on lexical similarity and may struggle with unfamiliar paraphrases.
- The similarity score is not a calibrated probability.
- The matching threshold requires further evaluation.
- The chatbot may occasionally match unrelated questions incorrectly.
- The application does not generate new answers using large language models.
- User authentication is not implemented.
- Session isolation is not a comprehensive security guarantee.
- Concurrent-user load capacity has not been benchmarked.
- Permanent cloud data storage is not guaranteed.
- Compatibility with other Python versions has not been verified.

## Development Roadmap

### Version 1.0 — FAQ Chatbot

- NLP-based FAQ matching
- Conversation management
- SQLite integration
- Interactive web interface
- Feedback system
- Personalized analytics
- Multi-user session isolation
- Automated testing
- Public deployment planned

### Version 2.0 — Intelligent AI Assistant (Planned)

- Hybrid FAQ and AI response architecture
- General-purpose question answering
- Context-aware conversations
- Improved natural language understanding
- Semantic similarity
- Expanded conversational capabilities

### Future Business Platform (Planned)

- Customizable business knowledge bases
- Administrative dashboard
- User authentication
- Support ticket management
- Document-based question answering
- Business analytics
- Deployment and scalability improvements

Future features are proposed development goals and are not implemented in the current release.

## Learning Outcomes

This project demonstrates practical experience in:

- Natural Language Processing
- Text preprocessing and vectorization
- Information retrieval
- Modular software architecture
- Object-oriented programming
- Database management
- SQL query design
- Web application development
- Session management
- Unit and integration testing
- Regression testing
- Debugging and troubleshooting
- Version control
- Software documentation

## Author

**KARN KUMAR**

Computer Science and Engineering Student  
KIIT University

GitHub: https://github.com/karnkr007

## Disclaimer

LearnHub is a fictional educational platform created for demonstration and learning purposes.

Its courses, pricing, subscriptions and refund policies are sample data. The application does not process actual payments, issue certificates, provide commercial educational services or operate a customer support team.
