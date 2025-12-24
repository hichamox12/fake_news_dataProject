import httpx
from datetime import datetime
from app.core.config import settings
from app.services.news_ingest.base import NewsProvider

class GDELTProvider(NewsProvider):
    name = "gdelt"

    async def fetch(self, query: str | None = None, limit: int = 20) -> list[dict]:
        q = query or "fake news OR misinformation OR deepfake"
        params = {
            "query": q,
            "mode": "ArtList",
            "format": "json",
            "maxrecords": min(limit, 250),
            "sort": "HybridRel",
        }
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.get(settings.GDELT_BASE_URL, params=params)
            r.raise_for_status()
            data = r.json()

        out = []
        for a in data.get("articles", []) or []:
            dt = a.get("seendate")
            published_at = None
            # GDELT seendate is often "YYYYMMDDhhmmss"
            if dt and len(dt) == 14:
                published_at = datetime.strptime(dt, "%Y%m%d%H%M%S")
            out.append({
                "provider": self.name,
                "title": a.get("title") or "",
                "description": a.get("summary"),
                "content": None,
                "url": a.get("url"),
                "published_at": published_at,
                "source": a.get("sourceCountry"),
                "language": a.get("language"),
            })
        return out
