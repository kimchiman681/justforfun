# Korea Travel Curator 🇰🇷

> Reddit 커뮤니티 기반 한국 관광지 큐레이션 플랫폼

해외 여행자들의 생생한 Reddit 리뷰와 AI 분석을 기반으로 한국 관광지를 추천하고, 최적의 여행 코스를 자동으로 생성해주는 플랫폼입니다.

## 주요 기능

- **Reddit 리뷰 자동 수집 및 AI 감성 분석** - 실제 여행자 리뷰 기반 인사이트
- **장소별 실시간 트렌드 및 인기도 분석** - 지금 뜨는 여행지 파악
- **YouTube, K-드라마 촬영지 등 멀티미디어 콘텐츠 통합** - 다양한 소스 연계
- **TSP 알고리즘 기반 최적 여행 동선 생성** - 효율적인 코스 추천
- **지역간 교통편 정보** - KTX, 고속버스, 지하철 연계
- **Kakao Map 기반 인터랙티브 코스 플래너** - 직관적인 여행 계획

## 기술 스택

### Frontend
- React.js / Next.js
- Tailwind CSS
- TypeScript

### Backend
- Python FastAPI
- PostgreSQL (장소 정보)
- MongoDB (리뷰 데이터)
- Redis (캐싱)

### AI/ML
- NER (Named Entity Recognition) - 장소명 추출
- BERT - 감성 분석
- TSP (Traveling Salesman Problem) - 동선 최적화

### External APIs
- Kakao Map API
- Reddit API (PRAW)
- ODsay API (대중교통)
- 코레일 API (KTX/SRT)
- 고속버스 API
- YouTube Data API

## 프로젝트 구조

```
korea-travel-curator/
├── frontend/           # Next.js 프론트엔드
│   ├── src/
│   │   ├── app/       # App Router
│   │   ├── components/
│   │   └── lib/
│   └── package.json
├── backend/            # FastAPI 백엔드
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   └── services/
│   └── requirements.txt
├── data-pipeline/      # 데이터 수집 파이프라인
│   ├── collectors/
│   ├── processors/
│   └── schedulers/
├── config/             # 설정 파일
├── scripts/            # 유틸리티 스크립트
├── docker-compose.yml
└── .env.example
```

## 빠른 시작

### 사전 요구사항
- Docker & Docker Compose
- Node.js 18+
- Python 3.11+

### 설치 및 실행

```bash
# 저장소 클론
git clone https://github.com/your-username/korea-travel-curator.git
cd korea-travel-curator

# 환경 변수 설정
cp .env.example .env
# .env 파일을 열어 필요한 API 키 입력

# Docker로 전체 스택 실행
docker-compose up -d

# 서비스 접속
# Frontend: http://localhost:3000
# Backend API Docs: http://localhost:8000/docs
# pgAdmin: http://localhost:5050
```

### 개발 모드 실행

```bash
# Frontend 개발 서버
cd frontend
npm install
npm run dev

# Backend 개발 서버
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API 문서

백엔드 서버 실행 후 아래 URL에서 API 문서를 확인할 수 있습니다:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 환경 변수

| 변수명 | 설명 | 필수 |
|--------|------|------|
| `REDDIT_CLIENT_ID` | Reddit API Client ID | O |
| `REDDIT_CLIENT_SECRET` | Reddit API Secret | O |
| `KAKAO_API_KEY` | Kakao Map API Key | O |
| `ODSAY_API_KEY` | ODsay 대중교통 API Key | O |
| `YOUTUBE_API_KEY` | YouTube Data API Key | X |
| `DATABASE_URL` | PostgreSQL 연결 문자열 | O |
| `MONGODB_URL` | MongoDB 연결 문자열 | O |
| `REDIS_URL` | Redis 연결 문자열 | O |

## 기여하기

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 라이선스

MIT License - 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

## 연락처

문의사항이나 제안이 있으시면 Issue를 생성해주세요.
