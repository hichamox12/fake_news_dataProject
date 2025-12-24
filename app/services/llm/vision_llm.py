import base64
import requests
from app.core.config import settings

SUPPORTED = {
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "webp": "image/webp",
}

def encode_image(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def analyze_image(path: str, query: str = "Analyze this image for deepfake or manipulation"):
    ext = path.split(".")[-1].lower()
    if ext not in SUPPORTED:
        raise ValueError("Unsupported image format")

    payload = {
        "model": settings.NVIDIA_VISION_MODEL,
        "messages": [
            {"role": "system", "content": "/think"},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": query},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{SUPPORTED[ext]};base64,{encode_image(path)}"
                        },
                    },
                ],
            },
        ],
        "max_tokens": 2048,
    }

    headers = {
        "Authorization": f"Bearer {settings.NVIDIA_VISION_API_KEY}",
        "Content-Type": "application/json",
    }

    r = requests.post(
        f"{settings.NVIDIA_NIM_BASE_URL}/chat/completions",
        headers=headers,
        json=payload,
    )

    r.raise_for_status()
    return r.json()
