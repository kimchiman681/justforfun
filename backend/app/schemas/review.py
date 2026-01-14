from pydantic import BaseModel
from typing import List, Literal
from datetime import datetime


class Review(BaseModel):
    id: str
    place_id: str
    source: Literal["reddit", "youtube", "blog"]
    content: str
    sentiment_score: float
    created_at: datetime
    author: str
    url: str

    class Config:
        from_attributes = True


class SentimentAnalysis(BaseModel):
    place_id: str
    overall_score: float
    positive_keywords: List[str]
    negative_keywords: List[str]
    review_count: int
    trend: Literal["rising", "stable", "declining"]
