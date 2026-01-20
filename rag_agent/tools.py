"""
Tool factory (placeholder).
Wraps text and visual retrievers as LangChain tools.
"""
from typing import List
# TODO: import actual retrievers

class ToolFactory:
    def __init__(self, text_retriever=None, visual_retriever=None):
        self.text_retriever = text_retriever
        self.visual_retriever = visual_retriever

    def create_tools(self) -> List:
        """Return tool list (placeholder)."""
        # TODO: wrap retriever methods with langchain_core.tools.tool
        return []
