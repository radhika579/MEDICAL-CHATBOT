# Pages

## `/` Chat Interface

Entry: planned `templates/index.html`

Dependencies:

- planned `static/styles.css`
- planned `static/app.js`

Purpose:

Doctor-like direct-message chat interface backed by the existing RAG pipeline.

## `/api/chat`

Entry: planned `app.py`

Dependencies:

- existing `connect_memory_with_llm.py` RAG setup, refactored into reusable functions.

Purpose:

Receives JSON `{ "message": "..." }` and returns a RAG-generated medical answer plus source metadata.
