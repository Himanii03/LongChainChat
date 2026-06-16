# LongChainChat

LongChainChat is a Natural Language to SQL application that enables users to interact with databases using plain English. Powered by Google Gemini and LangChain, it automatically generates SQL queries, validates them, executes them against a SQLite database, and returns human-readable responses.

Features
Natural language database querying
Automatic SQL generation using Gemini
SQL validation before execution
SQLite database integration
Conversational query interface
Human-readable response generation
LangChain-powered workflow
Tech Stack
Python
LangChain
Google Gemini API
SQLite
Scikit-learn
Pandas
How It Works
Loads the California Housing dataset into a SQLite database.
Converts user questions into SQL queries using Gemini.
Validates generated SQL statements.
Executes queries against the database.
Returns concise answers in natural language.
Example

User Query

What is the total population?

Response

The total population in the housing dataset is 1,426,115.
Installation
pip install -r requirements.txt
python app.py
Project Structure
LongChainChat/
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
Future Enhancements
Support for multiple databases (MySQL, PostgreSQL, SQL Server)
Chat history and context-aware conversations
Web-based user interface
Query visualization and analytics
