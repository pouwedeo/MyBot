from pydantic import BaseModel

class FeedbackIn(BaseModel):
    question: str
    answer: str
    feedback: str  # "like" | "dislike"

class FeedbackOut(BaseModel):
    id: int
    user_email: str
    question: str
    answer: str
    feedback: str

    class Config:
        model_config = {
            "from_attributes": True
        }
