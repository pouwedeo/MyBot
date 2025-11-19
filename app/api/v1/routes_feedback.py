from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.db import models, session
from app.schemas.feedback import FeedbackIn, FeedbackOut
from app.api.v1.routes_auth import get_current_user, TokenData
from uuid import uuid4
import shutil, os
from gtts import gTTS

router = APIRouter()

# ---- Like / Dislike ----
@router.post("/feedback", response_model=FeedbackOut)
def give_feedback(payload: FeedbackIn, db: Session = Depends(session.get_db)):
    fb = models.ChatFeedback(
        user_email="pouwedeotchazino@gmail.com",
        question=payload.question,
        answer=payload.answer,
        feedback=payload.feedback
    )
    db.add(fb)
    db.commit()
    db.refresh(fb)
    return fb

# ---- Copier une réponse ----
@router.get("/copy")
def copy_answer(answer: str, _: TokenData = Depends(get_current_user)):
    return {"copied_text": answer}

# ---- Partager une réponse (lien unique) ----
shared_answers: dict[str, str] = {}

@router.post("/share")
def share_answer(answer: str, _: TokenData = Depends(get_current_user)):
    token = str(uuid4())
    shared_answers[token] = answer
    return {"share_url": f"/shared/{token}"}

@router.get("/shared/{token}")
def get_shared_answer(token: str):
    if token not in shared_answers:
        raise HTTPException(status_code=404, detail="Not found")
    return {"answer": shared_answers[token]}

# ---- Lecture vocale ----
@router.post("/voice")
def voice_answer(answer: str, _: TokenData = Depends(get_current_user)):
    filename = f"tmp/{uuid4()}.mp3"
    os.makedirs("tmp", exist_ok=True)
    tts = gTTS(answer, lang="fr")
    tts.save(filename)
    return {"audio_file": filename}

# ---- Charger un fichier (PDF ou TXT vers RAG) ----


# ---- Modifier une question ----
from app.services.chat_pipeline import chat_pipeline

@router.post("/edit_question")
def edit_question(old_question: str, new_question: str, db: Session = Depends(session.get_db), current: TokenData = Depends(get_current_user)):
    reply = chat_pipeline.process_message(current.email, new_question, db)
    return {"old_question": old_question, "new_question": new_question, "new_reply": reply}
