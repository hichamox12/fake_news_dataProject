from openai import OpenAI
from app.core.config import settings

def get_text_llm_client() -> OpenAI:
    return OpenAI(
        base_url=settings.NVIDIA_NIM_BASE_URL,
        api_key=settings.NVIDIA_TEXT_API_KEY,
    )

async def analyze_fake_news(text: str, title: str | None = None) -> dict:
    client = NvidiaNIMClient()


    prompt = f"""
You are a fake news detection system.
Return ONLY valid JSON.

Fields:
- label: likely_true | likely_fake | uncertain
- confidence: 0..1
- reasons: array of strings

TITLE: {title}
TEXT: {text}
"""

    stream = client.chat.completions.create(
        model=settings.NVIDIA_TEXT_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=2048,
        extra_body={"chat_template_kwargs": {"enable_thinking": True}},
        stream=True,
    )

    full_response = ""
    for chunk in stream:
        if chunk.choices[0].delta.content:
            full_response += chunk.choices[0].delta.content

    import json
    return json.loads(full_response)
