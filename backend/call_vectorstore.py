import os
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()
CHROMA_DIR="vectorstore/call_chunks"
embeddings=HuggingFaceEmbeddings(model_name=os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"))

def build_vectorstore(docs):
    db=Chroma.from_documents(docs,embeddings,persist_directory=CHROMA_DIR)
    db.persist()
    return db

def get_context(query):
    db=Chroma(persist_directory=CHROMA_DIR,embedding_function=embeddings)
    results=db.similarity_search(query, k=5)
    return [doc.page_content for doc in results] 
