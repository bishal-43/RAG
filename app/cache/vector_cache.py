from app.cache.redis_client import redis_client
from langchain_core.documents import Document
import json

VECTOR_CACHE_TTL = 3600

def get_cached_docs(query):

    cache_key = f"vector:{query.strip().lower()}"

    docs = redis_client.get(cache_key)

    if docs:
        doc_dict = json.loads(docs)
        return [Document(page_content=d["page_content"], metadata=d["metadata"]) for d in doc_dict]
    
    return None


def save_cached_docs(query, docs):

    cache_key = f"vector:{query.strip().lower()}"

    doc_dicts = [{"page_content": doc.page_content, "metadata":doc.metadata} for doc in docs]

    redis_client.setex(cache_key, VECTOR_CACHE_TTL, json.dumps(doc_dicts) )