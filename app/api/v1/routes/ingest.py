from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.repositories.articles_repo import ArticlesRepo
from app.services.news_ingest.newsapi_provider import NewsAPIProvider
from app.services.news_ingest.gdelt_provider import GDELTProvider
from app.services.news_ingest.factcheck_provider import GoogleFactCheckProvider

router = APIRouter(prefix="/ingest")

class IngestRequest(BaseModel):
    provider: str = Field(..., examples=["newsapi", "gdelt", "google_factcheck"])
    query: str | None = None
    limit: int = 20

@router.post("/news")
async def ingest_news(req: IngestRequest):
    repo = ArticlesRepo()

    providers = {
        "newsapi": NewsAPIProvider(),
        "gdelt": GDELTProvider(),
        "google_factcheck": GoogleFactCheckProvider(),
    }
    if req.provider not in providers:
        raise HTTPException(status_code=400, detail=f"Unknown provider: {req.provider}")

    try:
        items = await providers[req.provider].fetch(query=req.query, limit=req.limit)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    saved = []
    for item in items:
        saved.append(await repo.insert_one(item))
    return {"inserted": len(saved), "items": saved}
