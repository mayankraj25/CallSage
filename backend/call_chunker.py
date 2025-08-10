from langchain.text_splitter import CharacterTextSplitter
from langchain_core.documents import Document

def chunk_transcript(text,metadata):
    splitter=CharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
    docs=splitter.create_documents([text],metadata=metadata)
    return docs
