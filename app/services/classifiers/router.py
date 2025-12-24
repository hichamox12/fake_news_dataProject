from app.services.classifiers.text_detector import detect_fake_news
from app.services.classifiers.image_detector import detect_fake_image
from app.services.classifiers.video_detector import detect_deepfake_video

async def analyze_input(
    *,
    text: str | None = None,
    title: str | None = None,
    image_bytes: bytes | None = None,
    image_filename: str | None = None,
    image_mime: str | None = None,
    video_bytes: bytes | None = None,
    video_filename: str | None = None,
) -> dict:

    if text and not image_bytes and not video_bytes:
        return {"type": "text", "result": await detect_fake_news(text=text, title=title)}

    if image_bytes:
        return {
            "type": "image",
            "result": await detect_fake_image(
                image_bytes=image_bytes,
                filename=image_filename,
                mime=image_mime or "image/jpeg"
            )
        }

    if video_bytes:
        return {"type": "video", "result": await detect_deepfake_video(video_bytes=video_bytes, filename=video_filename)}

    raise ValueError("Provide either text, image, or video.")
