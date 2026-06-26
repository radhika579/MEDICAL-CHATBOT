# Deployment

This app serves both the frontend chat UI and the backend RAG API from `app.py`.

## Required Environment Variables

Set these on the server or cloud platform:

```text
HF_TOKEN=your_hugging_face_token_here
HUGGINGFACE_REPO_ID=Qwen/Qwen2.5-1.5B-Instruct
HUGGINGFACE_PROVIDER=featherless-ai
HOST=0.0.0.0
PORT=8000
```

Do not commit `.env`.

## Local Production-Style Run

```powershell
python -m pip install -r requirements.txt
$env:HOST="0.0.0.0"
$env:PORT="8000"
python app.py
```

Open:

```text
http://127.0.0.1:8000
```

Health check:

```text
http://127.0.0.1:8000/health
```

## Docker

Build:

```powershell
docker build -t medical-rag-chatbot .
```

Run:

```powershell
docker run --env-file .env -p 8000:8000 medical-rag-chatbot
```

Open:

```text
http://127.0.0.1:8000
```

## Cloud Notes

- Start command: `python app.py`
- Health check path: `/health`
- Public port: use the platform-provided `PORT` environment variable.
- Keep `data/` and `vectorstore/` available in the deployed filesystem, because the RAG pipeline loads the FAISS index from `vectorstore/db_faiss`.
