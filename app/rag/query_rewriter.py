

import ollama

def rewrite_query(user_query):
    prompt = f"""
Rewrite the user question into a clear standalone search query for vector database.
Eliminate all conversational filler, pronouns, and unnecessary words.

User question:{user_query}

Rewritten search query: """
    
    response = ollama.chat(
        model="gemma2:2b",
        messages=[{"role":"user","content":prompt}],
        options={
            "temperature":0    # lower temperature for consistent, precise rewriting
        }
    )


    rewritten_query = response["message"]["content"].strip()

    rewritten_query = rewritten_query.strip('"').strip("'")

    if(len(rewritten_query)<2):
        return user_query

    return rewritten_query
    


