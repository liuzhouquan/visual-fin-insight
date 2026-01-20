"""
Graph edges / routing logic (placeholder).
"""
from typing import Literal
from langgraph.types import Send
from .graph_state import State

def route_after_rewrite(state: State):
    """Route based on whether question is clear."""
    if not state.get("question_is_clear", False):
        return "human_input"
    return [Send("process_question", {"question": q, "question_index": i, "messages": []}) for i, q in enumerate(state.get("rewritten_queries", []))]

def route_by_query_type(state: State) -> Literal["text_expert", "visual_expert", "multimodal_expert", "process_question"]:
    """Route based on detected query type."""
    qt = state.get("query_type", "text")
    if qt == "text":
        return "text_expert"
    if qt == "visual":
        return "visual_expert"
    if qt == "multimodal":
        return "multimodal_expert"
    return "process_question"
