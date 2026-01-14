from fastapi import APIRouter, HTTPException
from typing import List

from app.schemas.route import (
    RouteOptimizeRequest,
    RouteOptimizeResponse,
    TransportOption,
)

router = APIRouter()


@router.post("/optimize", response_model=RouteOptimizeResponse)
async def optimize_route(request: RouteOptimizeRequest):
    """
    TSP 알고리즘 기반 최적 동선 생성
    - 입력된 장소들의 최적 방문 순서 계산
    - 총 이동 거리 및 소요 시간 반환
    """
    if len(request.place_ids) < 2:
        raise HTTPException(
            status_code=400, detail="At least 2 places are required"
        )

    # TODO: Implement TSP algorithm
    return RouteOptimizeResponse(
        optimized_order=list(range(len(request.place_ids))),
        total_distance=0,
        total_duration=0,
        route_details=[],
    )


@router.get("/transport", response_model=List[TransportOption])
async def get_transport_options(from_place: str, to_place: str):
    """
    두 장소 간 교통편 조회
    - KTX/SRT
    - 고속버스
    - 지하철
    - 택시 (예상 요금)
    """
    # TODO: Implement transport API integration
    return []


@router.get("/transport/ktx", response_model=List[TransportOption])
async def get_ktx_options(departure: str, arrival: str, date: str = None):
    """
    KTX 시간표 조회
    """
    # TODO: Implement Korail API integration
    return []


@router.get("/transport/bus", response_model=List[TransportOption])
async def get_bus_options(departure: str, arrival: str, date: str = None):
    """
    고속버스 시간표 조회
    """
    # TODO: Implement bus API integration
    return []
