from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import crud, session
from app.schemas.rules import RuleCreate, RuleUpdate, RuleRead
from app.api.v1.routes_auth import get_current_user, TokenData

router = APIRouter()

@router.post("/", response_model=RuleRead)
def create_rule(rule: RuleCreate, db: Session = Depends(session.get_db)):
    return crud.create_rule(db, rule)

@router.get("/", response_model=list[RuleRead])
def read_rules(db: Session = Depends(session.get_db)):
    return crud.get_rules(db)

@router.get("/{rule_id}", response_model=RuleRead)
def read_rule(rule_id: int, db: Session = Depends(session.get_db)):
    db_rule = crud.get_rule(db, rule_id)
    if not db_rule:
        raise HTTPException(status_code=404, detail="Rule not found")
    return db_rule

@router.put("/{rule_id}", response_model=RuleRead)
def update_rule(rule_id: int, rule: RuleUpdate, db: Session = Depends(session.get_db)):
    db_rule = crud.update_rule(db, rule_id, rule)
    if not db_rule:
        raise HTTPException(status_code=404, detail="Rule not found")
    return db_rule

@router.delete("/{rule_id}")
def delete_rule(rule_id: int, db: Session = Depends(session.get_db)):
    db_rule = crud.delete_rule(db, rule_id)
    if not db_rule:
        raise HTTPException(status_code=404, detail="Rule not found")
    return {"message": "Rule deleted"}
