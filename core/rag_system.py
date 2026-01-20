"""
System bootstrap (placeholder).
"""
import uuid
import config
from rag_agent.graph import create_agent_graph
from rag_agent.tools import ToolFactory
# TODO: import real LLM/VLM and vector managers

class RAGSystem:
    def __init__(self, collection_name=config.TEXT_COLLECTION):
        self.collection_name = collection_name
        self.agent_graph = None
        self.thread_id = str(uuid.uuid4())
        # TODO: init vector db, retrievers, pipelines

    def initialize(self):
        """Build retrievers, tools, and graph."""
        # TODO: build LLM/VLM clients
        # llm = ...
        # vlm = ...
        # tools = ToolFactory(text_retriever, visual_retriever).create_tools()
        # self.agent_graph = create_agent_graph(llm, tools, vlm)
        pass

    def get_config(self):
        return {"configurable": {"thread_id": self.thread_id}}

    def reset_thread(self):
        if self.agent_graph and hasattr(self.agent_graph, "checkpointer"):
            try:
                self.agent_graph.checkpointer.delete_thread(self.thread_id)
            except Exception:
                pass
        self.thread_id = str(uuid.uuid4())
