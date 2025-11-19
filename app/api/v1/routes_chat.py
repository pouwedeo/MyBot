from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.api.v1.routes_auth import get_current_user, TokenData
from app.db.session import get_db
from app.services.chat_pipeline import chat_pipeline

router = APIRouter()

class ChatMessageIn(BaseModel):
    message: str

class ChatMessageOut(BaseModel):
    reply: str

class ChatHistoryOut(BaseModel):
    history: list[str]

@router.post("/message", response_model=ChatMessageOut)
def post_message(payload: ChatMessageIn,
                 db: Session = Depends(get_db)):
    """
    Traite un message via le pipeline complet :
    - règles dynamiques
    - NLP
    - mémoire de conversation
    """
    reply = chat_pipeline.process_message(payload.message, db)
    return {"reply": reply}

@router.get("/history", response_model=ChatHistoryOut)
def get_history(db: Session = Depends(get_db),
                current: TokenData = Depends(get_current_user)):
    """
    Récupère l'historique de conversation de l'utilisateur
    """
    history = chat_pipeline.get_conversation_history(current.email)
    return {"history": history}
