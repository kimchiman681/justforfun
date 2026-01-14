"""
YouTube 데이터 수집기
한국 여행 관련 동영상 정보 수집
"""

from googleapiclient.discovery import build
from typing import List, Dict, Any
import os


class YouTubeCollector:
    """YouTube API를 통한 한국 여행 관련 동영상 수집"""

    SEARCH_QUERIES = [
        "korea travel vlog",
        "seoul travel guide",
        "korean food tour",
        "busan travel",
        "jeju island trip",
        "k-drama filming location",
        "korean temple visit",
    ]

    def __init__(self):
        self.youtube = build(
            "youtube", "v3", developerKey=os.getenv("YOUTUBE_API_KEY")
        )

    async def search_videos(
        self, query: str, max_results: int = 50
    ) -> List[Dict[str, Any]]:
        """
        키워드로 동영상 검색

        Args:
            query: 검색 키워드
            max_results: 최대 결과 수

        Returns:
            검색된 동영상 리스트
        """
        request = self.youtube.search().list(
            part="snippet",
            q=query,
            type="video",
            maxResults=max_results,
            relevanceLanguage="en",
            order="viewCount",
        )
        response = request.execute()

        videos = []
        for item in response.get("items", []):
            videos.append(
                {
                    "id": item["id"]["videoId"],
                    "title": item["snippet"]["title"],
                    "description": item["snippet"]["description"],
                    "channel": item["snippet"]["channelTitle"],
                    "published_at": item["snippet"]["publishedAt"],
                    "thumbnail": item["snippet"]["thumbnails"]["high"]["url"],
                    "url": f"https://youtube.com/watch?v={item['id']['videoId']}",
                }
            )

        return videos

    async def get_video_details(self, video_id: str) -> Dict[str, Any]:
        """
        동영상 상세 정보 조회

        Args:
            video_id: YouTube 동영상 ID

        Returns:
            동영상 상세 정보
        """
        request = self.youtube.videos().list(
            part="snippet,statistics,contentDetails", id=video_id
        )
        response = request.execute()

        if not response.get("items"):
            return {}

        item = response["items"][0]
        return {
            "id": video_id,
            "title": item["snippet"]["title"],
            "description": item["snippet"]["description"],
            "channel": item["snippet"]["channelTitle"],
            "published_at": item["snippet"]["publishedAt"],
            "view_count": int(item["statistics"].get("viewCount", 0)),
            "like_count": int(item["statistics"].get("likeCount", 0)),
            "comment_count": int(item["statistics"].get("commentCount", 0)),
            "duration": item["contentDetails"]["duration"],
            "tags": item["snippet"].get("tags", []),
        }

    async def get_video_comments(
        self, video_id: str, max_results: int = 100
    ) -> List[Dict[str, Any]]:
        """
        동영상 댓글 수집

        Args:
            video_id: YouTube 동영상 ID
            max_results: 최대 댓글 수

        Returns:
            댓글 리스트
        """
        try:
            request = self.youtube.commentThreads().list(
                part="snippet",
                videoId=video_id,
                maxResults=max_results,
                order="relevance",
            )
            response = request.execute()

            comments = []
            for item in response.get("items", []):
                snippet = item["snippet"]["topLevelComment"]["snippet"]
                comments.append(
                    {
                        "id": item["id"],
                        "video_id": video_id,
                        "content": snippet["textDisplay"],
                        "author": snippet["authorDisplayName"],
                        "like_count": snippet["likeCount"],
                        "published_at": snippet["publishedAt"],
                    }
                )

            return comments
        except Exception:
            # 댓글이 비활성화된 경우
            return []
