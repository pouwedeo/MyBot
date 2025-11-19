import spacy
from typing import List

# Charger le modèle NLP (ici français)
nlp = spacy.load("fr_core_news_sm")

class NLPProcessor:
    def __init__(self):
        self.nlp = nlp

    def extract_entities(self, text: str) -> List[dict]:
        """
        Retourne une liste d'entités détectées dans le texte
        """
        doc = self.nlp(text)
        return [{"text": ent.text, "label": ent.label_} for ent in doc.ents]

    def detect_intent(self, text: str) -> str:
        """
        Détecte l'intention simple du message.
        Pour l'instant basé sur les mots-clés, mais on peut ajouter ML plus tard.
        """
        text_lower = text.lower()
        if any(x in text_lower for x in ["bonjour", "salut", "hello"]):
            return "greeting"
        if any(x in text_lower for x in ["merci", "thanks"]):
            return "thanks"
        if any(x in text_lower for x in ["aide", "help"]):
            return "help"
        if any(x in text_lower for x in ["prix", "tarif"]):
            return "price"
        if any(x in text_lower for x in ["horaire", "heures"]):
            return "hours"
        return "unknown"

    def generate_reply(self, text: str) -> str:
        """
        Génère une réponse basée sur l'intention détectée.
        """
        intent = self.detect_intent(text)
        if intent == "greeting":
            return "Salut ! Comment puis-je vous aider ?"
        elif intent == "thanks":
            return "Avec plaisir !"
        elif intent == "help":
            return "Je peux répondre à vos questions ou gérer vos items."
        elif intent == "price":
            return "Consultez la section items pour les tarifs."
        elif intent == "hours":
            return "Nos horaires : 9h-18h du lundi au vendredi."
        else:
            entities = self.extract_entities(text)
            if entities:
                ent_texts = ", ".join([e["text"] for e in entities])
                return f"Je vois que vous mentionnez : {ent_texts}. Pouvez-vous préciser ?"
            return f"Désolé, je n’ai pas compris : {text}"


# Singleton global utilisable dans les routes
nlp_processor = NLPProcessor()
