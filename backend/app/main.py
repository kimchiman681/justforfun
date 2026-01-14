from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.endpoints import places, reviews, routes
from app.core.config import settings

app = FastAPI(
    title="Korea Travel Curator API",
    description="Reddit 커뮤니티 기반 한국 관광지 큐레이션 플랫폼 API",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(places.router, prefix="/api/places", tags=["Places"])
app.include_router(reviews.router, prefix="/api/reviews", tags=["Reviews"])
app.include_router(routes.router, prefix="/api/routes", tags=["Routes"])


@app.get("/")
async def root():
    return {
        "message": "Korea Travel Curator API",
        "docs": "/docs",
        "version": "0.1.0",
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
