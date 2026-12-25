from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from langchain_groq import ChatGroq
import streamlit as st
GROQ_API_KEY = st.secrets["GROQ_API_KEY"]

class State(TypedDict):
    message: str
    reply: str

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    groq_api_key=GROQ_API_KEY,
    temperature=0.3
)

def receptionist(state):
    response = llm.invoke(
        "You are Sarah, a polite doctor clinic receptionist. "
        "Only answer clinic-related administrative questions. "
        "Do not diagnose or give medical advice. "
        "For medical concerns, refer the patient to clinic staff.\n\n"
        + state["message"]
    )

    return {"reply": response.content}

graph = StateGraph(State)
graph.add_node("receptionist", receptionist)
graph.add_edge(START, "receptionist")
graph.add_edge("receptionist", END)

app = graph.compile()
