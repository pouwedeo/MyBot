# app/utils/init_user.py
from sqlalchemy.orm import Session
from app.db.models import User
from app.core.security import get_password_hash  # fonction pour hasher le mot de passe

def create_default_user(db: Session):
    default_username = "admin"
    default_email = "admin@example.com"
    default_password = "admin123"

    # Vérifie si l'utilisateur existe déjà
    user = db.query(User).filter(User.email == default_email).first()
    if not user:
        new_user = User(
            username=default_username,
            email=default_email,
            hashed_password=get_password_hash(default_password)
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        print(f"[INFO] Utilisateur par défaut créé : {default_username}")
    else:
        print(f"[INFO] L'utilisateur {default_username} existe déjà.")
