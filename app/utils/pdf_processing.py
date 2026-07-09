from pathlib import Path
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from docx import Document
from langchain_core.documents import Document as LangchainDoc
from more_itertools import chunked

def process_file(file_paths: List[Path], location: str, vector_store):
    all_chunks = []
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)

    for file in file_paths:
        if file.suffix.lower() == ".pdf":
            loader = PyPDFLoader(file)
            docs = loader.load()
        elif file.suffix.lower() == ".docx":
            docs = load_docx(file)
    
        chunks = splitter.split_documents(docs)

        for chunk in chunks:
            chunk.metadata["location"] = location
        all_chunks.extend(chunks)

    for batch in chunked(all_chunks, 20):
        vector_store.add_documents(batch)

def load_docx(file_path: Path) -> List[LangchainDoc]:
    """Load .docx file and convert to LangChain documents"""
    doc = Document(file_path)
    full_text = "".join([para.text for para in doc.paragraphs])
    return [LangchainDoc(page_content=full_text, metadata={"source": str(file_path)})]