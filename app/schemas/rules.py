from pydantic import BaseModel
from typing import List, Optional

class RuleBase(BaseModel):
    pattern: str
    replies: List[str]
    priority: int = 1
    weights: Optional[List[float]] = None

class RuleCreate(RuleBase):
    pass

class RuleUpdate(RuleBase):
    pass

class RuleRead(RuleBase):
    id: int

    class Config:
        model_config = {
            "from_attributes": True
        }
