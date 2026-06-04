import ollama
import re

def keyword_compress(query, docs):

    query_word = set(re.findall(r"\w+",query.lower()))
    filtered_docs = []

    for doc in docs:
        content = doc.page_content if hasattr(doc, 'page_content') else str(doc)

        sentences = re.split(r'(?<=[.!?])\s+', content)

        for sentence in sentences:
            sentence_word = set(re.findall(r'\w+',sentence.lower()))

            if(query_word.intersection(sentence_word)):
                filtered_docs.append(sentence.strip())

    return filtered_docs



def llm_compress(query,docs):
    context = "\n".join(docs)

    prompt = f"""
Extract only the information relevant to question.
Questions:{query}
Context:{context}
Relevant information """
    
    response= ollama.chat(
        model="gemma2:2b",
        messages=[{'role':'user','content':prompt}],
        options={"temperatur":0}
    )

    return response['message']['content']



def compress_context(query,docs):

    # step 1: keyword compress
    keyword_filtered = keyword_compress(query,docs)

    if not keyword_filtered:
        keyword_filtered = [doc.page_content if hasattr(doc, 'page_content') else str(doc) for doc in docs]

    
    combined_text = "\n".join(keyword_filtered)

    if len(combined_text)>1500:
        compressed = llm_compress(query, keyword_filtered)
        return compressed
    
    return "\n".join(keyword_filtered)