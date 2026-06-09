from pydantic import BaseModel


class ComplaintRequest(BaseModel):
    complaint: str


class PredictionResponse(BaseModel):

    department: str

    department_confidence: float

    sentiment: str

    sentiment_confidence: float

    urgency: str

    urgency_confidence: float

    priority_score: int