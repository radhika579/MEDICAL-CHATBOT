from langchain_community.document_loaders.pdf import PyPDFLoader
from langchain_community.document_loaders.directory import DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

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


def main():
    documents = load_pdf_files(DATA_PATH)
    print("Length of PDF pages:", len(documents))

#Create Chunks
def create_chunks(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    text_chunks = text_splitter.split_documents(documents)
    return text_chunks


def main():
    documents = load_pdf_files(DATA_PATH)
    print("Length of PDF pages:", len(documents))

    text_chunks = create_chunks(documents)
    print("Length of Text Chunks:", len(text_chunks))


if __name__ == "__main__":
    main()

# Step 3: Create Vector Embeddings

def get_embedding_model():
    embedding_model=HuggingFaceEmbeddings(model_name="")
    return embedding model
# Step 4: Store embeddings in FAISS