import httpx
from datetime import datetime
from app.core.config import settings
from app.services.news_ingest.base import NewsProvider

class GoogleFactCheckProvider(NewsProvider):
    """Fetch fact-checked claims (useful as 'known good labels' for training/eval)."""
    name = "google_factcheck"

    async def fetch(self, query: str | None = None, limit: int = 20) -> list[dict]:
        if not settings.GOOGLE_FACTCHECK_API_KEY:
            raise RuntimeError("GOOGLE_FACTCHECK_API_KEY is missing in .env")

        q = query or "fake news"
        url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"
        params = {
            "query": q,
            "pageSize": min(limit, 50),
            "key": settings.GOOGLE_FACTCHECK_API_KEY,
        }

        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.get(url, params=params)
            r.raise_for_status()
            data = r.json()

        out = []
        for c in data.get("claims", []) or []:
            text = c.get("text") or ""
            claim_reviews = c.get("claimReview") or []
            best = claim_reviews[0] if claim_reviews else {}
            out.append({
                "provider": self.name,
                "title": f"FACTCHECK: {text[:120]}",
                "description": best.get("textualRating"),
                "content": text,
                "url": best.get("url") or "https://toolbox.google.com/factcheck/explorer",
                "published_at": datetime.fromisoformat(best["reviewDate"]) if best.get("reviewDate") else None,
                "source": best.get("publisher", {}).get("name"),
                "language": None,
                "factcheck": {
                    "rating": best.get("textualRating"),
                    "publisher": best.get("publisher"),
                }
            })
        return out
