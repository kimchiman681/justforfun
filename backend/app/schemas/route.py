from pydantic import BaseModel
from typing import List, Literal, Optional
from datetime import datetime


class RouteOptimizeRequest(BaseModel):
    place_ids: List[str]
    start_time: Optional[datetime] = None
    transport_preference: Literal["fastest", "cheapest", "balanced"] = "balanced"


class RouteSegment(BaseModel):
    from_place_id: str
    to_place_id: str
    distance: float  # km
    duration: int  # minutes
    transport_type: str


class RouteOptimizeResponse(BaseModel):
    optimized_order: List[int]
    total_distance: float  # km
    total_duration: int  # minutes
    route_details: List[RouteSegment]


class TransportOption(BaseModel):
    type: Literal["ktx", "srt", "bus", "subway", "taxi"]
    departure: str
    arrival: str
    duration: int  # minutes
    price: int  # KRW
    departure_time: Optional[str] = None
    arrival_time: Optional[str] = None
    availability: Optional[int] = None
