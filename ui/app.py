"""
UI entry (Gradio, placeholder).

Goal: 
- Upload PDF(s) -> trigger ingestion (chunk + index).
- Chat panel -> call agent graph to answer questions over indexed docs.
"""
import gradio as gr
from ui.gradio_app import create_gradio_ui


def main():
    """Launch Gradio app."""
    demo = create_gradio_ui()
    # TODO: adjust host/port and share flag as needed
    demo.launch(server_name="0.0.0.0", server_port=7860)


if __name__ == "__main__":
    main()
