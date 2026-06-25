import os
import warnings

warnings.filterwarnings(
    "ignore",
    message="`langchain-community` is being sunset.*",
    category=DeprecationWarning,
)

from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFaceEmbeddings,
    HuggingFaceEndpoint,
)


DB_FAISS_PATH = "vectorstore/db_faiss"
DEFAULT_EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_HUGGINGFACE_REPO_ID = "Qwen/Qwen2.5-1.5B-Instruct"
DEFAULT_HUGGINGFACE_PROVIDER = "featherless-ai"

CUSTOM_PROMPT_TEMPLATE = """
You are a gentle, human medical assistant with a doctor-like bedside manner.
Use only the provided context to answer the user's question.
If the answer is not in the context, say that you do not know from the available medical reference.
Do not invent facts, diagnoses, drug doses, or treatment plans.
For emergency symptoms, gently advise seeking urgent professional care.
Keep the tone calm, clear, and compassionate.
Start the answer directly. 

Context: {context}
"""

_qa_chain = None


def load_env_file(env_path=".env"):
    if not os.path.exists(env_path):
        return

    with open(env_path, "r", encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            os.environ.setdefault(key, value)


def get_hf_token():
    load_env_file()
    hf_token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACEHUB_API_TOKEN")
    if not hf_token:
        raise RuntimeError(
            "Missing Hugging Face API token. Set HF_TOKEN or "
            "HUGGINGFACEHUB_API_TOKEN in your environment or .env file."
        )
    os.environ.setdefault("HF_TOKEN", hf_token)
    os.environ.setdefault("HUGGINGFACEHUB_API_TOKEN", hf_token)
    return hf_token


def get_model_settings():
    return {
        "repo_id": os.environ.get("HUGGINGFACE_REPO_ID", DEFAULT_HUGGINGFACE_REPO_ID),
        "provider": os.environ.get("HUGGINGFACE_PROVIDER", DEFAULT_HUGGINGFACE_PROVIDER),
    }


def load_llm():
    settings = get_model_settings()
    endpoint = HuggingFaceEndpoint(
        repo_id=settings["repo_id"],
        provider=settings["provider"],
        temperature=0.4,
        huggingfacehub_api_token=get_hf_token(),
        max_new_tokens=512,
    )
    return ChatHuggingFace(llm=endpoint, model_id=settings["repo_id"])


def set_custom_prompt(custom_prompt_template):
    return ChatPromptTemplate.from_messages(
        [
            ("system", custom_prompt_template),
            ("human", "{question}"),
        ]
    )


def create_qa_chain():
    get_hf_token()
    embedding_model = HuggingFaceEmbeddings(model_name=DEFAULT_EMBEDDING_MODEL)
    db = FAISS.load_local(
        DB_FAISS_PATH,
        embedding_model,
        allow_dangerous_deserialization=True,
    )

    return RetrievalQA.from_chain_type(
        llm=load_llm(),
        chain_type="stuff",
        retriever=db.as_retriever(search_kwargs={"k": 5}),
        return_source_documents=True,
        chain_type_kwargs={"prompt": set_custom_prompt(CUSTOM_PROMPT_TEMPLATE)},
    )


def get_qa_chain():
    global _qa_chain
    if _qa_chain is None:
        _qa_chain = create_qa_chain()
    return _qa_chain


def clean_llm_response(text):
    for token in ("<|assistant|>", "<|user|>", "[/USER]", "[/ASSISTANT]"):
        text = text.replace(token, "")
    return text.strip()


def serialize_source_document(document):
    source = document.metadata.get("source", "unknown source")
    page = document.metadata.get("page_label") or document.metadata.get("page")
    return {
        "source": source,
        "page": page,
        "preview": document.page_content[:240].replace("\n", " ").strip(),
    }


def answer_question(user_query):
    if not user_query or not user_query.strip():
        raise ValueError("Please enter a medical question.")

    try:
        response = get_qa_chain().invoke({"query": user_query.strip()})
    except (StopIteration, ValueError) as exc:
        settings = get_model_settings()
        raise RuntimeError(
            "No compatible Hugging Face chat provider was found for "
            f"model '{settings['repo_id']}' and provider '{settings['provider']}'. "
            "Try another chat-capable model/provider pair with HUGGINGFACE_REPO_ID "
            "and HUGGINGFACE_PROVIDER."
        ) from exc

    return {
        "answer": clean_llm_response(response["result"]),
        "sources": [
            serialize_source_document(document)
            for document in response.get("source_documents", [])
        ],
    }


def print_source_documents(source_documents):
    print("SOURCE DOCUMENTS:")
    for document in source_documents:
        page_text = f", page {document['page']}" if document["page"] is not None else ""
        print(f"- {document['source']}{page_text}")


def main():
    user_query = input("Write Query Here: ")
    response = answer_question(user_query)
    print("RESULT:", response["answer"])
    print_source_documents(response["sources"])


if __name__ == "__main__":
    main()
