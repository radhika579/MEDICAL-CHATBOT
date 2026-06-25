from langchain_community.document_loaders.pdf import PyPDFLoader
from langchain_community.document_loaders.directory import DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Step 1: Load raw PDF(s)
DATA_PATH = "data/"

def load_pdf_files(data_path: str):
    loader = DirectoryLoader(
        data_path,
        glob="**/*.pdf",
        loader_cls=PyPDFLoader,
    )
    documents = loader.load()
    return documents

# Step 2: Create Chunks
def create_chunks(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    text_chunks = text_splitter.split_documents(documents)
    return text_chunks

# Step 3: Create Vector Embeddings
def get_embedding_model():
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return embedding_model

def main():
    print("Loading PDF documents...")
    documents = load_pdf_files(DATA_PATH)
    print("Length of PDF pages:", len(documents))

    print("Splitting documents into chunks...")
    text_chunks = create_chunks(documents)
    print("Length of Text Chunks:", len(text_chunks))

    print("Initializing embedding model...")
    embedding_model = get_embedding_model()

    # Step 4: Store embeddings in FAISS
    print("Storing embeddings in FAISS...")
    DB_FAISS_PATH = "vectorstore/db_faiss"
    db = FAISS.from_documents(text_chunks, embedding_model)
    db.save_local(DB_FAISS_PATH)
    print(f"FAISS vector store saved successfully to {DB_FAISS_PATH}")

if __name__ == "__main__":
    main()