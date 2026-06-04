from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from app.services.chatbot_service import generate_response
from fastapi.responses import StreamingResponse

router = APIRouter()

class ChatRequest(BaseModel):
    session_id:str
    message:str


@router.post("/chat")
async def chat(request: ChatRequest, background_tasks:BackgroundTasks):
    try:
        response=generate_response(
            request.session_id,
            request.message,
            background_tasks
            )
    
        if not response:
            raise ValueError("Empty response from chatbot")
    
        return StreamingResponse(
            response, 
            media_type="text/plain" 
        )
    
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"Chat serice error:{str(e)}")
    
    

