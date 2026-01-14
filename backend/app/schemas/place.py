from pydantic import BaseModel
from typing import List, Optional


class PlaceBase(BaseModel):
    name: str
    name_en: str
    region: str
    category: str
    description: str
    latitude: float
    longitude: float


class Place(PlaceBase):
    id: str
    rating: float
    review_count: int
    image_url: Optional[str] = None
    tags: List[str] = []
    trending_score: float = 0.0

    class Config:
        from_attributes = True


class PlaceCreate(PlaceBase):
    tags: List[str] = []


class PlaceList(BaseModel):
    places: List[Place]
    total: int


class PlaceTrending(BaseModel):
    id: str
    name: str
    region: str
    trending_score: float
    mention_count: int
    sentiment_change: float
    image_url: Optional[str] = None
