from sentence_transformers import CrossEncoder


# load reranker model
reranker = CrossEncoder("BAAI/bge-reranker-base")


def rerank(query, docs, top_k=3):

    if not docs:
        return []
    
    pairs = [[query, doc.page_content] for doc in docs]

    scores = reranker.predict(pairs)

    scored_docs = list(zip(docs, scores))

    scored_docs.sort(key=lambda x:x[1], reverse=True)

    top_docs = [doc for doc, score in scored_docs[:top_k]]

    return top_docs