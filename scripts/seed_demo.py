"""Seed a demo article in MongoDB."""
import asyncio
from app.repositories.articles_repo import ArticlesRepo

async def main():
    repo = ArticlesRepo()
    doc = await repo.insert_one({
        "provider": "manual",
        "title": "Demo: Example article",
        "description": "This is a demo entry.",
        "content": "Some content that might be true or false...",
        "url": "https://example.com",
        "published_at": None,
        "source": "example",
        "language": "en",
    })
    print("Inserted:", doc["id"])

if __name__ == "__main__":
    asyncio.run(main())
