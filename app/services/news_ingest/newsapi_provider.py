import httpx
from datetime import datetime
from app.core.config import settings
from app.services.news_ingest.base import NewsProvider

class NewsAPIProvider(NewsProvider):
    name = "newsapi"

    async def fetch(self, query: str | None = None, limit: int = 20) -> list[dict]:
        if not settings.NEWSAPI_KEY:
            raise RuntimeError("NEWSAPI_KEY is missing in .env")

        q = query or "fake news OR misinformation OR hoax OR deepfake"
        url = "https://newsapi.org/v2/everything"
        params = {
            "q": q,
            "pageSize": min(limit, 100),
            "sortBy": "publishedAt",
            "language": "en",
            "apiKey": settings.NEWSAPI_KEY,
        }

        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.get(url, params=params)
            r.raise_for_status()
            data = r.json()

        out = []
        for a in data.get("articles", []):
            published = a.get("publishedAt")
            out.append({
                "provider": self.name,
                "title": a.get("title") or "",
                "description": a.get("description"),
                "content": a.get("content"),
                "url": a.get("url"),
                "published_at": datetime.fromisoformat(published.replace("Z","+00:00")) if published else None,
                "source": (a.get("source") or {}).get("name"),
                "language": "en",
            })
        return out
