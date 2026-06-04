from app.database.db import SessionLocal
from app.models.chat_model import Chat

def log_chat_to_db(session_id:str, user_message:str, bot_response:str):
    db = SessionLocal()

    try:
        new_chat = Chat(
            session_id=session_id,
            user_message=user_message,
            bot_response=bot_response
        )

        db.add(new_chat)
        db.commit()

    except Exception as e:
        print(f"Database loging error:{e}")
        db.rollback()
    finally:
        db.close()