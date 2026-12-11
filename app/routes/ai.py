from fastapi import APIRouter

from app.schemas.ai import chatRequest
from app.service.llm_service import  ask_llm



router = APIRouter(prefix='/ai',tags=["AI"])


@router.post('/chat')
def chat(massages:str):
    
    
    
    answer= ask_llm(massages)
    
    return{
        "question":massages,
        "answer":answer
    }
