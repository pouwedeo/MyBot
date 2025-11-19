from sqlalchemy.orm import Session
from sqlalchemy import select
from app.db import models
from app.schemas.user import UserCreate
from app.core.security import get_password_hash, verify_password
from app.schemas.rules import RuleCreate, RuleUpdate


# ----- Users -----
def get_user_by_email(db: Session, email: str):
    return db.execute(select(models.User).where(models.User.email == email)).scalar_one_or_none()

def create_user(db: Session, user_in: UserCreate):
    user = models.User(email=user_in.email, hashed_password=get_password_hash(user_in.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

# ---- Chat Rules ----

def create_rule(db: Session, rule_in: RuleCreate):
    db_rule = models.ChatRule(
        pattern=rule_in.pattern,
        replies=json.dumps(rule_in.replies),
        priority=rule_in.priority,
        weights=json.dumps(rule_in.weights) if rule_in.weights else None,
    )
    db.add(db_rule)
    db.commit()
    db.refresh(db_rule)
    return db_rule

def get_rules(db: Session):
    return db.query(models.ChatRule).all()

def get_rule(db: Session, rule_id: int):
    return db.query(models.ChatRule).filter(models.ChatRule.id == rule_id).first()

def update_rule(db: Session, rule_id: int, rule_in: RuleUpdate):
    db_rule = get_rule(db, rule_id)
    if db_rule:
        db_rule.pattern = rule_in.pattern
        db_rule.replies = json.dumps(rule_in.replies)
        db_rule.priority = rule_in.priority
        db_rule.weights = json.dumps(rule_in.weights) if rule_in.weights else None
        db.commit()
        db.refresh(db_rule)
    return db_rule

def delete_rule(db: Session, rule_id: int):
    db_rule = get_rule(db, rule_id)
    if db_rule:
        db.delete(db_rule)
        db.commit()
    return db_rule