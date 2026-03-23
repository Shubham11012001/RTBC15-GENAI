from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec
import os
from dotenv import load_dotenv
import time


load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENV = os.getenv("PINECONE_ENV")
INDEX_NAME = "medical-chatbot"

print(f" API KEY {PINECONE_API_KEY} and PINECONE ENV {PINECONE_ENV}")

def ingest():
    # Load PDF
    print("We are inside ingest method")
    loader = PyPDFLoader("data/The Gale Encyclopedia of Medicine.pdf")
    documents = loader.load()
    print("have loaded the loader")
    # Split text
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=30
    )
    texts = splitter.split_documents(documents)
    print("post texts splitter")
    # Embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Init Pinecone
    pc = Pinecone(api_key=PINECONE_API_KEY)

    # Create index if not exists
    if INDEX_NAME not in [i.name for i in pc.list_indexes()]:
        pc.create_index(
            name=INDEX_NAME,
            dimension=384,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1"
            )
        )

    time.sleep(10)
    # Store embeddings
    # Store embeddings (LangChain wrapper)
    index = pc.Index(INDEX_NAME)

    vectorstore = PineconeVectorStore.from_documents(
        documents=texts,
        embedding=embeddings,
        index_name=INDEX_NAME
    )

    print("Data ingestion complete!")

if __name__ == "__main__":
    ingest()