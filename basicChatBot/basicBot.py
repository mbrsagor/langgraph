from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


class State(TypedDict):
    # Messages have the type "list". THe `add_messages` function
    # In the annotation defines how this state key should be update
    # (in this case, it appends messages to the list, rather than overwriting them)

    messages: Annotated[list, add_messages]
