 # app/rag/embeddings.py
import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from app.rag.hybrid_retrievar import hybrid_search
from dotenv import load_dotenv
from app.rag.reranker import rerank
from app.rag.query_rewriter import rewrite_query
from app.rag.context_compressor import compress_context
from app.rag.multi_query import generate_multi_queries
from app.cache.vector_cache import get_cached_docs,save_cached_docs


load_dotenv()


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = FAISS.load_local("data/knowledge_base",embeddings,allow_dangerous_deserialization=True)

def search_docs(query):
    
    docs = vector_store.similarity_search(query, k=3)
    
    context = "\n".join([doc.page_content for doc in docs])
    return context

def multi_queries_retrieve(query):
    queries = generate_multi_queries(query)
    all_docs = []

    for q in queries:
        docs = hybrid_search(q)
        

        for doc in docs:
            if doc not in all_docs:
                all_docs.append(doc)

    return all_docs


def retrieve_context(query):
    print("Query Received:",query)

    # rewrite query
    rewritten_query = rewrite_query(query)
    print("Query Rewritten:",rewritten_query)


    # caching 
    cached_docs = get_cached_docs(rewritten_query)

    if cached_docs:
        print("used Cached")
        docs = cached_docs
    else:       # if not chached then multi_queries_retrieve
        print("fetching new docs")
        docs = multi_queries_retrieve(rewritten_query)
        save_cached_docs(rewritten_query, docs)

    print("docs length:",len(docs))

    # rereank documents
    ranked_docs = rerank(rewritten_query, docs)
    print("reranked")


    # compress context
    print("\n🔍 RANKED DOCS CONTENT:")
    for d in ranked_docs:
        print("-", d.page_content)
    context = compress_context(rewritten_query, ranked_docs)
    print("context ready")
    print("\n🧠 FINAL CONTEXT:")
    print(context)

    return context