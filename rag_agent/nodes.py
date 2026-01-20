"""
Graph nodes (placeholder).
"""
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from .graph_state import State, AgentState

# TODO: import prompts and retrievers when implemented

def analyze_chat_and_summarize(state: State, llm):
    """Summarize conversation context (placeholder)."""
    # TODO: implement summary logic
    return {"text_context": None}


def analyze_and_rewrite_query(state: State, llm):
    """Rewrite or clarify query (placeholder)."""
    # TODO: implement query analysis and rewriting
    return {"question_is_clear": True, "rewritten_queries": [state["messages"][-1].content]}


def router_node(state: State, llm):
    """Classify query type: text / visual / multimodal."""
    # TODO: implement keyword + LLM classification
    return {"query_type": "multimodal"}


def text_expert_node(state: State, llm):
    """Handle text-only RAG (placeholder)."""
    # TODO: call text retriever and LLM for answer
    return {"messages": [AIMessage(content="[text expert answer placeholder]")], "text_context": None}


def visual_expert_node(state: State, llm, vlm):
    """Handle visual RAG (placeholder)."""
    # TODO: call visual retriever + VLM caption/analysis
    return {"messages": [AIMessage(content="[visual expert answer placeholder]")], "visual_context": []}


def multimodal_expert_node(state: State, llm, vlm):
    """Handle combined text + visual RAG (placeholder)."""
    # TODO: retrieve both modalities and fuse
    return {"messages": [AIMessage(content="[multimodal expert answer placeholder]")], "visual_context": []}


def agent_node(state: AgentState, llm_with_tools):
    """Sub-agent node (placeholder)."""
    # TODO: implement tool-calling agent logic
    return {"messages": [AIMessage(content="[agent placeholder]")]} 


def extract_final_answer(state: AgentState):
    """Extract final answer from messages (placeholder)."""
    return {"final_answer": "[final answer placeholder]", "agent_answers": []}


def aggregate_responses(state: State, llm):
    """Aggregate answers from sub-questions (placeholder)."""
    return {"messages": [AIMessage(content="[aggregated answer placeholder]")]}


def human_input_node(state: State):
    """Placeholder for human-in-the-loop."""
    return {}
