from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from app.services.classifiers.router import analyze_input
from app.repositories.articles_repo import ArticlesRepo

router = APIRouter(prefix="/analyze")

class AnalyzeTextRequest(BaseModel):
    title: str | None = None
    text: str
    article_id: str | None = None

@router.post("")
async def analyze_text(req: AnalyzeTextRequest):
    try:
        analysis = await analyze_input(text=req.text, title=req.title)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    if req.article_id and req.article_id != "string":
        repo = ArticlesRepo()
        updated = await repo.update_analysis(req.article_id, analysis)
        return {"analysis": analysis, "updated_article": updated}

    return {"analysis": analysis, "updated_article": None}

@router.post("/image")
async def analyze_image(file: UploadFile = File(...), article_id: str | None = None):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload an image file.")

    image_bytes = await file.read()
    try:
        analysis = await analyze_input(
            image_bytes=image_bytes,
            image_filename=file.filename,
            image_mime=file.content_type,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    if article_id and article_id != "string":
        repo = ArticlesRepo()
        updated = await repo.update_analysis(article_id, analysis)
        return {"analysis": analysis, "updated_article": updated}

    return {"analysis": analysis, "updated_article": None}
