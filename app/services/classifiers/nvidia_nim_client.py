import httpx
from tenacity import retry, stop_after_attempt, wait_exponential
from app.core.config import settings


class NvidiaNIMClient:
    def __init__(self, api_key: str, base_url: str | None = None) -> None:
        if not api_key:
            raise RuntimeError("NVIDIA API key is missing. Check .env (NVIDIA_TEXT_API_KEY / NVIDIA_VISION_API_KEY).")
        self.base_url = (base_url or settings.NVIDIA_NIM_BASE_URL).rstrip("/")
        self.api_key = api_key

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=8))
    async def chat(self, model: str, messages: list[dict], temperature: float = 0.2, max_tokens: int = 1024) -> dict:
        url = f"{self.base_url}/v1/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        async with httpx.AsyncClient(timeout=90) as client:
            r = await client.post(url, headers=headers, json=payload)
            r.raise_for_status()
            return r.json()
