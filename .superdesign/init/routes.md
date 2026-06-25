# Routes

This project currently has no frontend routes.

Existing runnable Python entry points:

- `connect_memory_with_llm.py` - command-line RAG question answering against the FAISS vector store.
- `create_memory_for_llm.py` - builds the FAISS vector store from PDFs in `data/`.

Planned UI routes:

- `/` - doctor-like RAG chat interface.
- `/api/chat` - JSON endpoint for user message input and RAG answer output.
