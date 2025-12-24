from datetime import datetime
from bson import ObjectId
from app.db.mongo import get_db

COLLECTION = "articles"

def _to_str_id(doc: dict) -> dict:
    doc["id"] = str(doc.pop("_id"))
    return doc

class ArticlesRepo:
    async def insert_one(self, article: dict) -> dict:
        db = get_db()
        article["created_at"] = datetime.utcnow()
        res = await db[COLLECTION].insert_one(article)
        doc = await db[COLLECTION].find_one({"_id": res.inserted_id})
        return _to_str_id(doc)

    async def list(self, limit: int = 50) -> list[dict]:
        db = get_db()
        cursor = db[COLLECTION].find({}).sort("published_at", -1).limit(limit)
        return [_to_str_id(d) async for d in cursor]

    async def get(self, id_: str) -> dict | None:
        db = get_db()
        try:
            oid = ObjectId(id_)
        except Exception:
            return None
        doc = await db[COLLECTION].find_one({"_id": oid})
        return _to_str_id(doc) if doc else None

    async def update_analysis(self, id_: str, analysis: dict) -> dict | None:
        db = get_db()
        try:
            oid = ObjectId(id_)
        except Exception:
            return None
        await db[COLLECTION].update_one({"_id": oid}, {"$set": {"analysis": analysis}})
        doc = await db[COLLECTION].find_one({"_id": oid})
        return _to_str_id(doc) if doc else None
