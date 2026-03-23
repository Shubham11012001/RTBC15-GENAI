from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain.llms import CTransformers

from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone

import os
from dotenv import load_dotenv

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = "medical-chatbot"

print(f"API KEY loaded: {PINECONE_API_KEY is not None}")

def get_qa_chain():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    pc = Pinecone(api_key=PINECONE_API_KEY)

    index = pc.Index(INDEX_NAME)

    vectorstore = PineconeVectorStore(
        index=index,
        embedding=embeddings
    )

    llm = CTransformers(
        model="models/llama-2-7b-chat.ggmlv3.q2_K.bin",
        model_type="llama",
        config={
            "max_new_tokens": 1000,
            "temperature": 0.5
        }
    )

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(
            search_kwargs={"k": 2}
        )
    )

    return qa