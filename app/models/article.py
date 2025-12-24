from datetime import datetime
from pydantic import BaseModel, Field, HttpUrl

class ArticleIn(BaseModel):
    provider: str = Field(..., examples=["newsapi", "gdelt"])
    title: str
    description: str | None = None
    content: str | None = None
    url: HttpUrl
    published_at: datetime | None = None
    source: str | None = None
    language: str | None = None

class ArticleOut(ArticleIn):
    id: str
    created_at: datetime
    analysis: dict | None = None
