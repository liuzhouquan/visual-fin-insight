# Visual-Fin-Insight (skeleton)

Scaffold for a multi-modal financial RAG/agent. Code is placeholder-only; fill TODOs as you implement ingestion, retrieval, orchestration, and UI.

## Goal: “See the chart, talk about it”
We target real multimodal QA over financial reports:
- Dual embedding: text index + image/chart index (e.g., Nomic Embed text + vision).
- Text queries can retrieve both text chunks and charts because the vision encoder maps text queries into the same vector space as chart embeddings.
- Fusion: retrieved text and images are passed together to a VLM/LLM (e.g., Qwen-VL or Claude multimodal) to generate answers that cite both numeric/text context and chart evidence.
- Metadata-driven grounding: keep page, section, chart title/bbox so “see chart on page 12” is traceable.

## Structure (all placeholders)
- config.py: paths, model/placeholders, collection names, PDF params.
- ingestion/: text_pipeline.py, visual_pipeline.py.
- retrieval/: text_retriever.py, visual_retriever.py.
- db/: vector_db_manager.py, parent_store_manager.py.
- rag_agent/: LangGraph wiring (graph.py, nodes.py, edges.py, graph_state.py, prompts.py, schemas.py, tools.py).
- core/: rag_system.py, document_manager.py.
- ui/: Gradio app entry (`app.py` + `gradio_app.py`) with:
  - Ingestion tab: upload PDFs -> call ingestion pipelines (TODO).
  - Chat tab: text questions -> call LangGraph agent (TODO).
- util/: helper utilities.

## Recommended implementation path
1) Config: set model names (text + vision embeddings), LLM/VLM endpoints, data/output paths.
2) Ingestion:
   - Text: parse PDFs (unstructured/llamaparse), chunk, store metadata (page, section).
   - Visual: extract charts/images, optional OCR/caption, store metadata (page, title, bbox), push to image index.
3) Retrieval:
   - TextRetriever: dense/hybrid + rerank → text chunks + metadata.
   - VisualRetriever: vision embeddings → chart/image hits + metadata.
4) Orchestration (LangGraph):
   - Optional router (text/visual/multimodal).
   - text_expert / visual_expert / multimodal_expert nodes retrieve and call LLM/VLM.
   - aggregate node merges partial answers.
5) UI: chat, display answers with cited text + charts, show page/title metadata.

## How “see the chart, talk about it” works
1) Indexing: text chunks → text_collection; charts/images → image_collection (vision embeddings).
2) Query: user text → encoded twice (text encoder for text index, vision encoder for image index) → parallel retrieval (similarity_top_k + image_similarity_top_k).
3) Fusion: pass retrieved text + images (with metadata) to VLM/LLM; prompt it to ground answers in both modalities.
4) Grounding: surface metadata (page, section, chart title) in responses so users can locate evidence.
