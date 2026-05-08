import os
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

RAW_DIR = "data/raw_docs"
DB_DIR = "vectordb"

def read_pdf(path):
    reader = PdfReader(path)
    return "\n".join([p.extract_text() or "" for p in reader.pages])

docs = []
for f in os.listdir(RAW_DIR):
    if f.endswith(".pdf"):
        text = read_pdf(os.path.join(RAW_DIR, f))
        docs.append(text)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=900,
    chunk_overlap=150
)

chunks = []
for d in docs:
    chunks.extend(splitter.split_text(d))

embed = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.from_texts(chunks, embed)
db.save_local(DB_DIR)

print("Vector DB created successfully")