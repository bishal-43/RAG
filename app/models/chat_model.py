from sqlalchemy  import Column, Integer, String, Text, DateTime
from app.database.db import Base
from datetime import datetime,timezone



class Chat(Base):
    __tablename__ = "chats"


    id = Column(Integer, primary_key=True, index=True)
    session_id= Column(String, index=True)
    user_message = Column(Text)
    bot_response = Column(Text)
    created_at = Column(DateTime, default=lambda:datetime.now(timezone.utc))



