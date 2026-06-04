from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from rank_bm25 import BM25Okapi
from langchain_core.documents import Document

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = FAISS.load_local(
    "data/knowledge_base",
    embeddings,
    allow_dangerous_deserialization=True
)

docs = vector_store.docstore._dict.values()
texts = [doc.page_content for doc in docs]

tokenized_corpus= [text.split(" ") for text in texts]

bm25 = BM25Okapi(tokenized_corpus)


def hybrid_search(query, k=3):

    # vector search
    vector_docs = vector_store.similarity_search(query,k=k)

    #Bm25 keyword search
    tokenized_query = query.split(" ")
    bm25_scores = bm25.get_scores(tokenized_query)

    bm25_top_indices=sorted(
        range(len(bm25_scores)),
        key=lambda i: bm25_scores[i],
        reverse=True
    )[:k]

    all_docs_list = list(docs)
    bm25_docs = [all_docs_list[i] for i in bm25_top_indices]

    #merge result
    combined_docs= list(vector_docs)
    existing_content = {doc.page_content for doc in combined_docs}

    for doc in bm25_docs:
        if doc.page_content not in existing_content:
            combined_docs.append(doc)
            existing_content.add(doc.page_content)

    final_docs = combined_docs[:k]
    
    

    return final_docs