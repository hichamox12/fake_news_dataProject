from fastapi import APIRouter, HTTPException
from app.repositories.articles_repo import ArticlesRepo

router = APIRouter(prefix="/articles")

@router.get("")
async def list_articles(limit: int = 50):
    repo = ArticlesRepo()
    return {"items": await repo.list(limit=limit)}

@router.get("/{article_id}")
async def get_article(article_id: str):
    repo = ArticlesRepo()
    doc = await repo.get(article_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Not found")
    return doc
