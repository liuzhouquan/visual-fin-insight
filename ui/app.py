"""
UI entry (placeholder).
Use Streamlit or Gradio to chat with the agent graph.
"""
import streamlit as st
from core.rag_system import RAGSystem


def main():
    st.title("Visual-Fin-Insight (skeleton)")
    system = RAGSystem()
    system.initialize()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    user_input = st.chat_input("Ask about the report...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        st.chat_message("user").write(user_input)

        # TODO: invoke agent graph when wired
        st.chat_message("assistant").write("[placeholder answer]")

    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])


if __name__ == "__main__":
    main()
