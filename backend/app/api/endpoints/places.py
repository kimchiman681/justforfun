from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional

from app.schemas.place import Place, PlaceList, PlaceTrending

router = APIRouter()


@router.get("/", response_model=PlaceList)
async def get_places(
    region: Optional[str] = None,
    category: Optional[str] = None,
    limit: int = Query(default=20, le=100),
    offset: int = 0,
):
    """
    장소 목록 조회
    - region: 지역 필터 (서울, 부산, 제주 등)
    - category: 카테고리 필터 (관광지, 맛집, 카페 등)
    """
    # TODO: Implement database query
    return PlaceList(places=[], total=0)


@router.get("/trending", response_model=List[PlaceTrending])
async def get_trending_places(limit: int = Query(default=10, le=50)):
    """
    실시간 인기 장소 조회
    Reddit 언급량, 감성 점수 기반 트렌딩 장소
    """
    # TODO: Implement trending algorithm
    return []


@router.get("/region/{region}", response_model=PlaceList)
async def get_places_by_region(region: str):
    """
    지역별 장소 조회
    """
    # TODO: Implement database query
    return PlaceList(places=[], total=0)


@router.get("/{place_id}", response_model=Place)
async def get_place(place_id: str):
    """
    장소 상세 정보 조회
    """
    # TODO: Implement database query
    raise HTTPException(status_code=404, detail="Place not found")


@router.get("/{place_id}/related", response_model=List[Place])
async def get_related_places(place_id: str, limit: int = 5):
    """
    연관 장소 추천
    같은 지역, 비슷한 카테고리의 장소 추천
    """
    # TODO: Implement recommendation logic
    return []
