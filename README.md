
# LearnHub FAQ Chatbot

An NLP-based FAQ chatbot designed to automate common customer support queries for a fictional online learning platform called LearnHub.

The application uses TF-IDF vectorization and cosine similarity to identify relevant FAQ responses. It also includes persistent conversation history, user feedback and an analytics dashboard.

## Features

- Natural language question processing
- TF-IDF-based FAQ matching
- Cosine similarity scoring
- Automatic intent identification
- Greeting and fallback responses
- Persistent conversation history using SQLite
- Multiple conversation sessions
- Helpful and not-helpful feedback
- Frequently asked questions analytics
- Unanswered question tracking
- Interactive Streamlit interface
- 62 automated tests

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Scikit-learn | TF-IDF and cosine similarity |
| Streamlit | Web interface |
| SQLite | Conversation and feedback storage |
| Pandas | Analytics and tabular data |
| JSON | FAQ knowledge base |
| Pytest | Automated testing |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[Chat Manager]
    C --> D[Response Engine]
    D --> E[NLP Engine]
    E --> F[FAQ Knowledge Base]
    E --> G[TF-IDF and Cosine Similarity]
    G --> D
    D --> C
    C --> H[SQLite Database]
    C --> B
    B --> I[Feedback Manager]
    I --> H
    H --> J[Analytics Dashboard]
```

## How It Works

1. The user enters a question through the Streamlit interface.
2. The chat manager receives and validates the input.
3. The NLP engine preprocesses the question.
4. TF-IDF converts the question into a numerical vector.
5. Cosine similarity compares it with existing FAQ patterns.
6. The best matching intent is selected.
7. If the similarity score is below the configured threshold, a fallback response is returned.
8. The conversation is stored in SQLite.
9. Users can provide feedback on chatbot responses.
10. Conversation and feedback data are displayed in the analytics dashboard.

## Algorithms

### TF-IDF

Term Frequency-Inverse Document Frequency converts text into numerical vectors based on the importance of words across a collection of documents.

The chatbot uses TF-IDF to represent FAQ patterns and incoming user questions.

### Cosine Similarity

Cosine similarity measures the similarity between two vectors.

Formula:

Cosine Similarity = (A · B) / (||A|| × ||B||)

The chatbot selects the FAQ pattern with the highest similarity score.

The current matching threshold is 0.20. This is a configurable experimental threshold, not a validated accuracy guarantee.

## Supported FAQ Categories

- Pricing
- Refund policy
- Courses
- Certificates
- Login and account access
- Customer support
- Mobile access
- Offline learning
- Course duration
- Language availability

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
│   └── test_chat_manager.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

The SQLite database is automatically created during application initialization and is excluded from version control.

## Installation

Download or clone this repository and open the project directory in a terminal.

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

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
| Total | 62 | 62 |

All 62 automated tests passed in the combined test run on Windows using Python 3.14.5.

The tests cover input preprocessing, intent matching, fallback responses, database persistence, conversation isolation and feedback management.

The test pass rate does not represent overall chatbot prediction accuracy.

## Analytics Dashboard

The analytics dashboard provides information about:

- Total messages
- Helpful responses
- Not-helpful responses
- Messages without feedback
- Frequently asked questions
- Unanswered questions

These insights can help identify gaps in the FAQ knowledge base.

## Limitations

- The chatbot is limited to its predefined FAQ knowledge base.
- TF-IDF relies on lexical similarity and may struggle with unfamiliar paraphrases.
- The similarity score is not a calibrated probability.
- The matching threshold requires further evaluation.
- The application does not generate new answers using large language models.
- Authentication and multi-user access control are not implemented.
- Compatibility with other Python versions has not been verified.

## Future Improvements

- Semantic similarity using sentence embeddings
- Multilingual question support
- Improved intent classification
- Larger FAQ knowledge base
- Threshold optimization using labeled evaluation data
- User authentication
- Administrative FAQ management
- Deployment and scalability improvements

## Learning Outcomes

This project demonstrates practical experience in:

- Natural Language Processing
- Text preprocessing and vectorization
- Information retrieval
- Modular software architecture
- Database management
- Web application development
- Unit and integration testing
- Software documentation

## Author

Nityanand Kumar

Computer Science and Engineering Student  
KIIT University

## Disclaimer

LearnHub is a fictional educational platform created for demonstration and learning purposes. Its courses, pricing and policies are sample data.
