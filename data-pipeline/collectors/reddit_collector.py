"""
Reddit 데이터 수집기
r/korea, r/koreatravel, r/seoul 등에서 여행 관련 게시물 수집
"""

import praw
from typing import List, Dict, Any
from datetime import datetime
import os


class RedditCollector:
    """Reddit API를 통한 한국 여행 관련 게시물 수집"""

    SUBREDDITS = [
        "korea",
        "koreatravel",
        "seoul",
        "busan",
        "jejuisland",
        "livinginkorea",
    ]

    SEARCH_KEYWORDS = [
        "travel korea",
        "visit korea",
        "korea trip",
        "korean food",
        "seoul travel",
        "busan travel",
        "jeju island",
        "korean temple",
        "k-drama location",
    ]

    def __init__(self):
        self.reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
            user_agent=os.getenv("REDDIT_USER_AGENT", "KoreaTravelCurator/0.1"),
        )

    async def collect_posts(
        self, subreddit: str, limit: int = 100, time_filter: str = "month"
    ) -> List[Dict[str, Any]]:
        """
        특정 서브레딧에서 게시물 수집

        Args:
            subreddit: 서브레딧 이름
            limit: 수집할 게시물 수
            time_filter: 기간 필터 (hour, day, week, month, year, all)

        Returns:
            수집된 게시물 리스트
        """
        posts = []
        sub = self.reddit.subreddit(subreddit)

        for post in sub.top(time_filter=time_filter, limit=limit):
            posts.append(
                {
                    "id": post.id,
                    "title": post.title,
                    "content": post.selftext,
                    "author": str(post.author),
                    "score": post.score,
                    "num_comments": post.num_comments,
                    "created_utc": datetime.fromtimestamp(post.created_utc),
                    "url": post.url,
                    "subreddit": subreddit,
                    "permalink": f"https://reddit.com{post.permalink}",
                }
            )

        return posts

    async def collect_comments(self, post_id: str) -> List[Dict[str, Any]]:
        """
        특정 게시물의 댓글 수집

        Args:
            post_id: Reddit 게시물 ID

        Returns:
            댓글 리스트
        """
        comments = []
        submission = self.reddit.submission(id=post_id)
        submission.comments.replace_more(limit=0)

        for comment in submission.comments.list():
            comments.append(
                {
                    "id": comment.id,
                    "post_id": post_id,
                    "content": comment.body,
                    "author": str(comment.author),
                    "score": comment.score,
                    "created_utc": datetime.fromtimestamp(comment.created_utc),
                }
            )

        return comments

    async def search_posts(
        self, query: str, limit: int = 50
    ) -> List[Dict[str, Any]]:
        """
        키워드로 게시물 검색

        Args:
            query: 검색 키워드
            limit: 검색 결과 수

        Returns:
            검색된 게시물 리스트
        """
        posts = []

        for post in self.reddit.subreddit("all").search(
            query, limit=limit, sort="relevance"
        ):
            posts.append(
                {
                    "id": post.id,
                    "title": post.title,
                    "content": post.selftext,
                    "author": str(post.author),
                    "score": post.score,
                    "subreddit": str(post.subreddit),
                    "created_utc": datetime.fromtimestamp(post.created_utc),
                    "url": post.url,
                }
            )

        return posts


if __name__ == "__main__":
    import asyncio

    async def main():
        collector = RedditCollector()
        posts = await collector.collect_posts("korea", limit=10)
        print(f"Collected {len(posts)} posts")
        for post in posts[:3]:
            print(f"- {post['title']}")

    asyncio.run(main())
