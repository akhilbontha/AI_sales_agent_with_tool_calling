from fastapi import APIRouter
from fastapi import HTTPException
from config.settings import settings
from config.llm_config import LLMClient
from models.chat_request_model import chatrequestmodel
from models.chat_response_model import chatresponsemodel
from services.chat_service import chatservice

chat_router = APIRouter(prefix="/chat")
chat_service = chatservice()

@chat_router.post("")
def sales_chat(chat_request: chatrequestmodel):
    ai_reply = chat_service.ai_chat(chat_request)
    return ai_reply
    #return chatresponsemodel(ai_reply=ai_reply)
