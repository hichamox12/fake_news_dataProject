from fastapi import APIRouter
from app.api.v1.routes import ingest, analyze, articles

api_router = APIRouter()
api_router.include_router(ingest.router, tags=["ingest"])
api_router.include_router(analyze.router, tags=["analyze"])
api_router.include_router(articles.router, tags=["articles"])
