"""
Graph construction (placeholder) using LangGraph.
"""
from functools import partial
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import ToolNode, tools_condition

from .graph_state import State, AgentState
from .nodes import (
    analyze_chat_and_summarize,
    analyze_and_rewrite_query,
    router_node,
    text_expert_node,
    visual_expert_node,
    multimodal_expert_node,
    aggregate_responses,
    agent_node,
    extract_final_answer,
    human_input_node,
)
from .edges import route_after_rewrite, route_by_query_type


def create_agent_graph(llm, tools_list, vlm=None):
    """Create main graph (placeholder)."""
    llm_with_tools = llm.bind_tools(tools_list) if tools_list else llm
    tool_node = ToolNode(tools_list) if tools_list else None
    checkpointer = InMemorySaver()

    # Subgraph for tool-calling agent (optional)
    agent_builder = StateGraph(AgentState)
    agent_builder.add_node("agent", partial(agent_node, llm_with_tools=llm_with_tools))
    if tool_node:
        agent_builder.add_node("tools", tool_node)
        agent_builder.add_conditional_edges("agent", tools_condition, {"tools": "tools", END: "extract_answer"})
        agent_builder.add_edge("tools", "agent")
    agent_builder.add_node("extract_answer", extract_final_answer)
    agent_builder.add_edge(START, "agent")
    agent_builder.add_edge("extract_answer", END)
    agent_subgraph = agent_builder.compile()

    # Main graph
    graph_builder = StateGraph(State)
    graph_builder.add_node("summarize", partial(analyze_chat_and_summarize, llm=llm))
    graph_builder.add_node("analyze_rewrite", partial(analyze_and_rewrite_query, llm=llm))
    graph_builder.add_node("router", partial(router_node, llm=llm))
    graph_builder.add_node("human_input", human_input_node)
    graph_builder.add_node("text_expert", partial(text_expert_node, llm=llm))
    graph_builder.add_node("visual_expert", partial(visual_expert_node, llm=llm, vlm=vlm))
    graph_builder.add_node("multimodal_expert", partial(multimodal_expert_node, llm=llm, vlm=vlm))
    graph_builder.add_node("process_question", agent_subgraph)
    graph_builder.add_node("aggregate", partial(aggregate_responses, llm=llm))

    graph_builder.add_edge(START, "summarize")
    graph_builder.add_edge("summarize", "analyze_rewrite")
    graph_builder.add_conditional_edges("analyze_rewrite", route_after_rewrite)
    graph_builder.add_edge("human_input", "analyze_rewrite")
    graph_builder.add_edge("analyze_rewrite", "router")
    graph_builder.add_conditional_edges("router", route_by_query_type)
    graph_builder.add_edge(["text_expert", "visual_expert", "multimodal_expert", "process_question"], "aggregate")
    graph_builder.add_edge("aggregate", END)

    agent_graph = graph_builder.compile(
        checkpointer=checkpointer,
        interrupt_before=["human_input"],
    )
    return agent_graph
