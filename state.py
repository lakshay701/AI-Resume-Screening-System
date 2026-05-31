from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    #Hold the full message (user + AI + tool messages)
    messages: Annotated[list, add_messages]