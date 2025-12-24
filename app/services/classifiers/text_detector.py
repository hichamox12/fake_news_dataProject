import json
from app.core.config import settings
from app.services.classifiers.nvidia_nim_client import NvidiaNIMClient

SYSTEM_PROMPT = """You are a fake-news detection assistant.
Given a news article, return JSON with:
- label: one of ["likely_true","likely_fake","uncertain"]
- confidence: 0..1
- reasons: list of short bullet reasons
- suggested_verifications: list of steps (sources to check, reverse search, etc.)
IMPORTANT: If information is insufficient, prefer "uncertain".
Respond with ONLY valid JSON (no markdown).
"""

async def detect_fake_news(text: str, title: str | None = None) -> dict:
    client = NvidiaNIMClient(api_key=settings.NVIDIA_TEXT_API_KEY)
    content = f"TITLE: {title or ''}\n\nTEXT:\n{text}"

    res = await client.chat(
        model=settings.NVIDIA_TEXT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": content},
        ],
        temperature=0.1,
        max_tokens=1200,
    )

    raw = res["choices"][0]["message"]["content"]
    return json.loads(raw)
