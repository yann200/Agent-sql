import os
from typing import List, Tuple
from utils.load_config import LoadConfig
from langchain_community.utilities import SQLDatabase
from langchain_classic.chains import create_sql_query_chain
from langchain_community.tools.sql_database.tool import QuerySQLDataBaseTool
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from operator import itemgetter
from sqlalchemy import create_engine
from langchain_community.agent_toolkits import create_sql_agent
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
import langchain
langchain.debug = True

APPCFG = LoadConfig()


class ChatBot:
    """
    A ChatBot class capable of responding to messages using different modes of operation.
    It can interact with SQL databases, leverage language chain agents for Q&A,
    and use embeddings for Retrieval-Augmented Generation (RAG) with ChromaDB.
    """
    @staticmethod
    def respond(chatbot: List, message: str) -> Tuple:
        """
        Respond to a message based on the given chat and application functionality types.

        Args:
            chatbot (List): A list representing the chatbot's conversation history.
            message (str): The user's input message to the chatbot.
            chat_type (str): Describes the type of the chat (interaction with SQL DB or RAG).
            app_functionality (str): Identifies the functionality for which the chatbot is being used (e.g., 'Chat').

        Returns:
            Tuple[str, List, Optional[Any]]: A tuple containing an empty string, the updated chatbot conversation list,
                                             and an optional 'None' value. The empty string and 'None' are placeholder
                                             values to match the required return type and may be updated for further functionality.
                                             Currently, the function primarily updates the chatbot conversation list.
        """
        # Always run the SQL-DB logic directly
        if os.path.exists(APPCFG.sqldb_directory):
            db = SQLDatabase.from_uri(f"sqlite:///{APPCFG.sqldb_directory}")
            execute_query = QuerySQLDataBaseTool(db=db)

            custom_sql_prompt = PromptTemplate(
                    input_variables=["input", "table_info", "top_k"],
                    template="""
            You are an expert SQL assistant.

            NEVER add a LIMIT clause unless the user explicitly requests it.
            NEVER truncate or summarize SQL outputs.
            Always return the full result set.

            The user may specify a top_k value, but you must ignore it unless explicitly requested.
            top_k = {top_k}

            Given the following tables:
            {table_info}

            User request:
            {input}

            Write ONLY the SQL query. Do not add explanations.
            """
                )

            write_query = create_sql_query_chain(
                llm=APPCFG.langchain_llm,
                db=db,
                prompt=custom_sql_prompt
            )


            answer_prompt = PromptTemplate.from_template(APPCFG.agent_llm_system_role)
            answer = answer_prompt | APPCFG.langchain_llm | StrOutputParser()

            clean_query_runnable = RunnableLambda(lambda x: x.replace("SQLQuery:", "").strip())
            get_query = RunnableLambda(lambda d: d["query"])

            chain = (
                RunnablePassthrough.assign(query=write_query)
                .assign(result=get_query | clean_query_runnable | execute_query)
                | answer
            )

            response = chain.invoke({"question": message})

        else:
            chatbot.append(
                (message, "SQL DB does not exist. Please first create the 'sqldb.db'.")
            )
            return "", chatbot, None

        # Append messages to chatbot
        chatbot.append({"role": "user", "content": message})
        chatbot.append({"role": "assistant", "content": response})

        return "", chatbot