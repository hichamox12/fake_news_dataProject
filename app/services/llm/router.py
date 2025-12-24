from app.services.llm.text_llm import analyze_fake_news
from app.services.llm.vision_llm import analyze_image

async def analyze_input(*, text: str | None = None, image_path: str | None = None):
    if text:
        return {
            "type": "text",
            "result": await analyze_fake_news(text),
        }

    if image_path:
        return {
            "type": "image",
            "result": analyze_image(image_path),
        }

    raise ValueError("No input provided")
