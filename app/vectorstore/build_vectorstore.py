import os
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
file_path = os.path.join(BASE_DIR, "data", "raw_data.txt")

with open(file_path,"r", encoding="utf-8") as f:
    raw_text = f.read()


    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap = 30,
        length_function = len,
        is_separator_regex=False
    )

docs = text_splitter.create_documents([raw_text],metadatas=[{"source": "chasmawala_knowledge"}])


# create embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# create Faiss index

vector_store = FAISS.from_documents(docs,embeddings)

vector_store.save_local("data/knowledge_base")

print("Vector Database created")