from app.models.chat_model import Chat

def get_chat_history(db, session_id):

    chats = db.query(Chat)\
        .filter(Chat.session_id == session_id)\
        .order_by(Chat.id.desc())\
        .limit(5)\
        .all()
    
    messages = []

    for chat in reversed(chats):
        messages.append({'role':'user', 'content':chat.user_message})
        messages.append({'role':'assistant', 'content':chat.bot_response})

    return messages