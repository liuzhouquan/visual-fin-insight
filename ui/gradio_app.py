"""
Gradio UI (placeholder) for "upload -> index -> chat" workflow.

High-level behavior (to be implemented):
- Let the user upload one or more PDF files.
- On upload, call DocumentManager / ingestion pipelines to parse, chunk, and index.
- Provide a chat interface that sends user questions to the LangGraph agent.
- Display answers along with any relevant chart images and metadata (page, title).
"""
from typing import List, Tuple
import gradio as gr

from core.rag_system import RAGSystem


def _init_system() -> RAGSystem:
    """Create and initialize the RAG system (placeholder)."""
    system = RAGSystem()
    # TODO: wire real initialization (vector DB, retrievers, graph)
    system.initialize()
    return system


def _ingest_pdfs(files: List[gr.File], system: RAGSystem) -> str:
    """Handle PDF upload and trigger ingestion (placeholder).

    Expected behavior:
    - For each uploaded file, pass its path/bytes to DocumentManager.add_documents.
    - Under the hood, ingestion pipelines will:
        * Extract text + images/charts.
        * Chunk text and build metadata (page, section, etc.).
        * Extract charts/images and build metadata (page, title, bbox).
        * Push text/image nodes into the appropriate vector stores.
    - Return a status message for the UI.
    """
    # TODO: implement ingestion; for now just echo placeholder
    if not files:
        return "No files uploaded."
    filenames = [f.name for f in files]
    # Example (future):
    # system.document_manager.add_documents([f.name for f in files])
    return f"[TODO] Ingestion not implemented yet. Received files: {', '.join(filenames)}"


def _chat(
    message: str,
    history: List[Tuple[str, str]],
    system: RAGSystem,
) -> Tuple[List[Tuple[str, str]], str]:
    """Chat handler (placeholder).

    Expected behavior:
    - Convert history into LangGraph messages if needed.
    - Call system.agent_graph.invoke(...) with the latest user message.
    - Extract final answer + any visual context (charts) from graph state.
    - Append assistant answer to history and return.
    """
    # TODO: call LangGraph agent; for now just echo placeholder
    history = history or []
    history.append((message, "[placeholder answer from agent]"))
    return history, ""


def create_gradio_ui() -> gr.Blocks:
    """Create the Gradio Blocks UI for Visual-Fin-Insight."""
    system = _init_system()

    with gr.Blocks(title="Visual-Fin-Insight") as demo:
        gr.Markdown("# Visual-Fin-Insight\nUpload financial reports and chat about text + charts (skeleton).")

        with gr.Tab("Ingestion"):
            gr.Markdown(
                "### Upload PDF reports\n"
                "On upload, the system should parse, chunk, and index both text and charts (TODO)."
            )
            upload = gr.File(
                file_count="multiple",
                file_types=[".pdf"],
                label="Upload PDF files",
            )
            ingest_btn = gr.Button("Ingest")
            ingest_status = gr.Textbox(
                label="Ingestion status",
                interactive=False,
            )

            ingest_btn.click(
                fn=_ingest_pdfs,
                inputs=[upload, gr.State(system)],
                outputs=ingest_status,
            )

        with gr.Tab("Chat"):
            gr.Markdown(
                "### Ask questions about the ingested reports\n"
                "The agent should use both text and visual context (charts) when implemented."
            )
            chatbot = gr.Chatbot(label="Visual-Fin-Insight Chat")
            msg = gr.Textbox(label="Your question")
            clear_btn = gr.Button("Clear")

            def _chat_wrapper(message, history, system_state):
                return _chat(message, history, system_state)

            msg.submit(
                fn=_chat_wrapper,
                inputs=[msg, chatbot, gr.State(system)],
                outputs=[chatbot, msg],
            )
            clear_btn.click(fn=lambda: ([], ""), outputs=[chatbot, msg])

    return demo

