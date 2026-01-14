from fastapi import APIRouter, Query
from typing import List

from app.schemas.review import Review, SentimentAnalysis

router = APIRouter()


@router.get("/place/{place_id}", response_model=List[Review])
async def get_reviews_by_place(
    place_id: str,
    source: str = None,
    limit: int = Query(default=20, le=100),
    offset: int = 0,
):
    """
    장소별 리뷰 조회
    - source: 리뷰 소스 필터 (reddit, youtube, blog)
    """
    # TODO: Implement MongoDB query
    return []


@router.get("/sentiment/{place_id}", response_model=SentimentAnalysis)
async def get_sentiment_analysis(place_id: str):
    """
    장소 감성 분석 결과 조회
    - 전체 감성 점수
    - 긍정/부정 키워드
    - 트렌드 분석
    """
    # TODO: Implement sentiment analysis
    return SentimentAnalysis(
        place_id=place_id,
        overall_score=0.0,
        positive_keywords=[],
        negative_keywords=[],
        review_count=0,
        trend="stable",
    )


@router.get("/recent", response_model=List[Review])
async def get_recent_reviews(limit: int = Query(default=10, le=50)):
    """
    최근 수집된 리뷰 조회
    """
    # TODO: Implement MongoDB query
    return []
