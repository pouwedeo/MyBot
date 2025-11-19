from  sqlalchemy import Column, Integer, String, Boolean, DateTime, func, Float
from app.db.session import  Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ChatRule(Base):
    __tablename__ = "chat_rules"

    id = Column(Integer, primary_key=True, index=True)
    pattern = Column(String, nullable=False)
    replies = Column(String, nullable=False)  # Stockage sous forme JSON (liste de réponses)
    priority = Column(Integer, default=1)
    weights = Column(String, nullable=True)   # JSON (liste de poids)

class ChatFeedback(Base):
    __tablename__ = "chat_feedback"

    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String, nullable=False)
    question = Column(String, nullable=False)
    answer = Column(String, nullable=False)
    feedback = Column(String, nullable=True)