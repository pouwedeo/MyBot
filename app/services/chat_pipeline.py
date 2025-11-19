from typing import List, Dict
from app.services.chat_rules import chat_rules
from app.services.chat_nlp import nlp_processor
from app.services.chat_rag import ChatbotWithMemory
from sqlalchemy.orm import Session

class ConversationMemory:
    """
    Mémoire simple des conversations par utilisateur (email)
    """
    def __init__(self):
        self.memory: Dict[str, List[str]] = {}

    def add_message(self, user: str, message: str):
        if user not in self.memory:
            self.memory[user] = []
        self.memory[user].append(message)

    def get_history(self, user: str) -> List[str]:
        return self.memory.get(user, [])

# Singleton mémoire globale
conversation_memory = ConversationMemory()


class ChatPipeline:
    def __init__(self):
        self.rules = chat_rules
        self.nlp = nlp_processor
        self.memory = conversation_memory

    """def process_message(self,  message: str, db: Session, user_email: str = "pouwedeotchazino@gmail.com") -> str:
        # 1️ Charger les règles dynamiques depuis DB
        self.rules.load_from_db(db)

        # 2️ Vérifier les règles dynamiques
        reply = self.rules.get_reply(message)
        if reply:
            self.memory.add_message(user_email, f"User: {message}")
            self.memory.add_message(user_email, f"Bot: {reply}")
            return reply

        # 3️ NLP si aucune règle
        reply = self.nlp.generate_reply(message)
        self.memory.add_message(user_email, f"User: {message}")
        self.memory.add_message(user_email, f"Bot: {reply}")
        return reply"""

    def get_conversation_history(self, user_email: str) -> List[str]:
        return self.memory.get_history(user_email)

    def process_message(self, message: str, db: Session, user_email: str = "pouwedeotchazino@gmail.com") -> str:
        # Règles dynamiques
        self.rules.load_from_db(db)
        reply = self.rules.get_reply(message)
        if reply:
            self.memory.add_message(user_email, f"User: {message}")
            self.memory.add_message(user_email, f"Bot: {reply}")
            return reply

        # NLP basique
        reply = self.nlp.generate_reply(message)
        if "Désolé, je n’ai pas compris" not in reply:
            self.memory.add_message(user_email, f"User: {message}")
            self.memory.add_message(user_email, f"Bot: {reply}")
            return reply

        # Fallback → RAG (OpenAI LLM + base documentaire)
        reply = ChatbotWithMemory.generate_with_rag(message)
        self.memory.add_message(user_email, f"User: {message}")
        self.memory.add_message(user_email, f"Bot: {reply}")
        return reply
# Singleton pipeline
chat_pipeline = ChatPipeline()
