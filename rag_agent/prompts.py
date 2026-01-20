"""
Prompt placeholders.
"""

def get_query_type_classification_prompt() -> str:
    return """Classify the user query as text / visual / multimodal."""


def get_text_expert_prompt() -> str:
    return """You are a text RAG expert. Answer using provided text context only."""


def get_visual_expert_prompt() -> str:
    return """You are a chart/image analysis expert. Use visual context and be precise."""


def get_aggregation_prompt() -> str:
    return """Merge multiple partial answers into one concise response."""
