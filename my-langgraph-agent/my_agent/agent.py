"""A minimal LangGraph chat agent.

This graph has a single node that sends the incoming messages to an LLM
and returns the response. It's meant as a working starting point you can
extend with tools, additional nodes, or conditional routing.

No DigitalOcean-specific code is used here, so this same graph runs
identically with `langgraph dev` on your laptop and inside a DigitalOcean
LangGraph agent.
"""

import os

from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, MessagesState, StateGraph

llm = ChatOpenAI(
    model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
    temperature=0,
)


def call_model(state: MessagesState) -> dict:
    """Send the running message history to the LLM and append its reply."""
    response = llm.invoke(state["messages"])
    return {"messages": [response]}


builder = StateGraph(MessagesState)
builder.add_node("call_model", call_model)
builder.add_edge(START, "call_model")
builder.add_edge("call_model", END)

# This is the compiled graph object that langgraph.json points to.
agent = builder.compile()
