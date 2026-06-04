
from app.database.db import SessionLocal
import ollama
from app.models.chat_model import Chat 
from app.rag.embeddings import search_docs
from app.services.prevoius_chat import get_chat_history
from app.rag.prompt import build_prompt
from app.rag.embeddings import retrieve_context
from app.cache.query_cache import get_cached_response,save_cached_response

from app.services.db_logger import log_chat_to_db


# client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_response(session_id, user_message: str, background_tasks):

    cached = get_cached_response(user_message)

    if cached:
        yield cached
        return


    context = retrieve_context(user_message)

    prompt = build_prompt(context, user_message)

    db = SessionLocal()

    try:

        history = get_chat_history(db,session_id)

        messages = history + [{
            'role':'user', 'content': user_message
        }]

        response = ollama.chat(
            model="gemma2:2b",
            messages=[{'role':'user','content':prompt}],
            stream=True
        )

        full_reply =""
        for chunk in response:
            content = chunk["message"]["content"]
            full_reply += content
            yield content


    

        

        background_tasks.add_task(log_chat_to_db, session_id, user_message, full_reply)
        background_tasks.add_task(save_cached_response, user_message, full_reply)

        
    except Exception as e:
        print(f"Error in generate_reponse:{e}")
        
    
    finally:
        db.close()

    
