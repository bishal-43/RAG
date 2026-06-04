import ollama
import re

def generate_multi_queries(query):

    prompt = f"""
Generate three alternative search queries for the following question.
Qusetion:{query}
Return each query on new line. Provide only the queries, one per line, without numbers or introductory text. """
    

    
    response=ollama.chat(
        model="gemma2:2b",
        messages=[{'role':'user','content':prompt}]
    )

    queries = response['message']['content']

    lines = queries.split("\n")
    processed_queries = []

    for line in lines:
        clean_line = line.strip()

        if not clean_line:
            continue

        clean_line = re.sub(r'^[\d\.\-\*\s]+', '', clean_line)

        clean_line = clean_line.strip('"').strip("'")

        if clean_line:
            processed_queries.append(clean_line)

    

    final_queries = [query] + processed_queries[:3]

    return final_queries