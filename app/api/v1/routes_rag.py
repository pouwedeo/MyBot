import io

from fastapi import APIRouter, Depends, UploadFile
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from app.services.chat_rag import  get_embedding_model, split_documents, create_vector_store,load_pdf, SRC_CHROMA
from app.api.v1.routes_auth import get_current_user, TokenData

router = APIRouter()

class DocIn(BaseModel):
    documents: list[str]

@router.post("/upload")
async def upload_pdf(file: UploadFile):
    """
    Upload d’un document PDF pour enrichir la base Chroma
    """
    try:
        # Lire le contenu du fichier
        content = await file.read()

        # Convertir en buffer compatible avec load_pdf
        buffer = io.BytesIO(content)

        # Charger le document depuis le buffer
        docs = load_pdf(buffer)
        docs_split = split_documents(docs)

        # Générer les embeddings et créer la base
        embeddings = get_embedding_model()
        create_vector_store(docs_split, embeddings, persist_directory=SRC_CHROMA)

        return {"status": "success", "message": f"{file.filename} ajouté à la base documentaire."}

    except Exception as e:
        return {"status": "error", "message": str(e)}

