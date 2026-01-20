"""
Graph state definitions (placeholder).
"""
from typing import List, Optional, Literal
from langgraph.graph import MessagesState

class State(MessagesState):
    # Core dialogue
    query_type: Optional[Literal["text", "visual", "multimodal"]] = None
    text_context: Optional[str] = None
    visual_context: Optional[List[dict]] = None
    question_is_clear: bool = False
    original_query: str = ""
    rewritten_queries: List[str] = []
    agent_answers: List[dict] = []

class AgentState(MessagesState):
    question: str = ""
    question_index: int = 0
    final_answer: str = ""
    visual_context: Optional[List[dict]] = None
