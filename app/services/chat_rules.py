import json
import random
import re
from sqlalchemy.orm import Session
from app.db.models import ChatRule

class ChatRuleEngine:
    def __init__(self):
        self.rules = []

    def load_from_db(self, db: Session):
        self.rules = []
        for row in db.query(ChatRule).all():
            replies = json.loads(row.replies)
            weights = json.loads(row.weights) if row.weights else None
            self.rules.append({
                "pattern": re.compile(row.pattern, re.IGNORECASE),
                "replies": replies,
                "priority": row.priority,
                "weights": weights,
            })

    def get_reply(self, message: str) -> str | None:
        candidates = []
        for rule in self.rules:
            if rule["pattern"].search(message):
                candidates.append(rule)
        if not candidates:
            return None
        # choisir la règle la plus prioritaire
        best = max(candidates, key=lambda r: r["priority"])
        if len(best["replies"]) == 1:
            return best["replies"][0]
        return random.choices(best["replies"], weights=best["weights"], k=1)[0]


chat_rules = ChatRuleEngine()
