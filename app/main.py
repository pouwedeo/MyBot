from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from app.db import models
from app.db.session import engine
from app.api.v1 import routes_auth
from app.api.v1 import routes_chat
from app.api.v1 import  routes_rules
from app.api.v1 import routes_rag
from app.api.v1 import routes_feedback

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Chatbot API with JWT")
origins = [
    "http://localhost:4200",
    "http://127.0.0.1:4200",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # Autorise Angular
    allow_credentials=True,      # Nécessaire pour JWT/cookies
    allow_methods=["*"],         # Toutes les méthodes (GET, POST, etc.)
    allow_headers=["*"],         # Tous les headers (incl. Authorization)
)

# Routers
app.include_router(routes_auth.router, prefix="/auth", tags=["auth"])
app.include_router(routes_chat.router, prefix="/chat", tags=["chat"])
app.include_router(routes_rules.router, prefix="/rules", tags=["rules"])
app.include_router(routes_rag.router, prefix="/rag", tags=["rag"])
app.include_router(routes_feedback.router, prefix="/feedback", tags=["feedback"])
