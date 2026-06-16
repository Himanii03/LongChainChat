import ssl

ssl._create_default_https_context = ssl._create_unverified_context


import os
import sqlite3
from operator import itemgetter

from sklearn.datasets import fetch_california_housing

from langchain.chains import create_sql_query_chain
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_community.utilities import SQLDatabase
from langchain_community.tools.sql_database.tool import QuerySQLDataBaseTool
from langchain_core.runnables import RunnablePassthrough

# ---------------------------------------------------
# Configure API Key
# ---------------------------------------------------

os.environ["GOOGLE_API_KEY"] = "Api_key*******************"

# ---------------------------------------------------
# Create Database
# ---------------------------------------------------

housing_data = fetch_california_housing(as_frame=True)
housing_df = housing_data.frame

conn = sqlite3.connect("database.db")

housing_df.to_sql(
    "housing",
    conn,
    index=False,
    if_exists="replace"
)

# ---------------------------------------------------
# Connect Database with LangChain
# ---------------------------------------------------

db = SQLDatabase.from_uri("sqlite:///database.db")

# ---------------------------------------------------
# Initialize Gemini
# ---------------------------------------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0
)

# ---------------------------------------------------
# Generate SQL Query
# ---------------------------------------------------

write_query_chain = create_sql_query_chain(llm, db)

# ---------------------------------------------------
# Validate Generated SQL
# ---------------------------------------------------

validate_prompt = PromptTemplate(
    input_variables=["not_formatted_query"],
    template="""
    You are given text containing a SQL query.

    Extract only the SQL query.

    Ensure the query is valid and executable.

    Avoid markdown formatting.

    Text:
    {not_formatted_query}
    """
)

validate_chain = (
    write_query_chain
    | validate_prompt
    | llm
    | StrOutputParser()
)

# ---------------------------------------------------
# Execute Query
# ---------------------------------------------------

execute_query = QuerySQLDataBaseTool(db=db)

# ---------------------------------------------------
# Generate Final Answer
# ---------------------------------------------------

answer_prompt = PromptTemplate.from_template("""
You are given:

Original Question: {question}

SQL Query:
{query}

SQL Result:
{result}

Provide a concise natural language answer.
""")

answer_chain = (
    RunnablePassthrough.assign(query=validate_chain)
    .assign(result=itemgetter("query") | execute_query)
    | answer_prompt
    | llm
    | StrOutputParser()
)

# ---------------------------------------------------
# Chat Loop
# ---------------------------------------------------

print("Text-to-SQL Chatbot (Type 'exit' to quit)\n")

while True:
    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    answer = answer_chain.invoke({"question": question})

    print("\nAnswer:")
    print(answer)
    print("-" * 50)
