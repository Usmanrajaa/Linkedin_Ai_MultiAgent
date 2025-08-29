from states.state import GraphState
from langchain_core.messages import AIMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0,
    max_retries=2,
    api_key=st.secrets.get("GROQ_API_KEY")
)


def general_question(state: GraphState) -> dict:
    """
    Handles general conversation or questions that don't match any specific tool.

    Args:
        state: The current state of the graph, containing the conversation history.

    Returns:
        A dictionary with the AI's chat response.
    """
    print("---AGENT: Handling General Question---")

    messages = state.get('messages', [])
    convo = messages[-4:]  # use last 4 messages as recent context

    # System instruction (treated as AIMessage when no SystemMessage is available)
    system_instruction = AIMessage(content="You are a helpful and friendly AI career coach. Answer the user's general question.")

    prompt_messages = [system_instruction] + convo

    try:
        response = llm.invoke(prompt_messages)
    except Exception as e:
        print(f"GENERAL QUESTION AGENT ERROR: {e}")
        error_msg = AIMessage(content="Sorry, I'm having trouble answering that question right now. Please try again later.")
        return {"messages": [error_msg]}

    return {"messages": [response]}
