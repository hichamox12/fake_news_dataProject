import cv2
import tempfile
import numpy as np
from app.services.classifiers.image_detector import detect_fake_image

async def detect_deepfake_video(video_bytes: bytes, filename: str | None = None) -> dict:
    # Save video to temp
    with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as f:
        f.write(video_bytes)
        path = f.name

    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        return {"label": "uncertain", "confidence": 0.0, "reasons": ["Cannot open video"], "suggested_verifications": []}

    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 0
    picks = [0, frame_count // 2, max(frame_count - 1, 0)] if frame_count > 2 else [0]

    results = []
    for idx in picks:
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, frame = cap.read()
        if not ok:
            continue

        # encode frame -> jpg bytes
        ok2, buf = cv2.imencode(".jpg", frame)
        if not ok2:
            continue

        r = await detect_fake_image(buf.tobytes(), filename=f"{filename or 'video'}_frame{idx}.jpg", mime="image/jpeg")
        results.append(r)

    cap.release()

    if not results:
        return {"label": "uncertain", "confidence": 0.0, "reasons": ["No frames extracted"], "suggested_verifications": []}

    # Aggregate (simple)
    # If any frame says likely_fake with confidence >= 0.6 => likely_fake
    any_fake = any(x.get("label") == "likely_fake" and float(x.get("confidence", 0)) >= 0.6 for x in results)
    if any_fake:
        return {
            "label": "likely_fake",
            "confidence": max(float(x.get("confidence", 0)) for x in results),
            "reasons": ["At least one key frame shows signs of manipulation/AI generation."],
            "frames": results,
            "suggested_verifications": ["Run a dedicated deepfake video model for higher accuracy."]
        }

    return {
        "label": "uncertain",
        "confidence": 0.5,
        "reasons": ["Key frames look plausible, but video-level deepfake cues may be missed by frame-only analysis."],
        "frames": results,
        "suggested_verifications": ["Use a dedicated deepfake detector (recommended) for real accuracy."]
    }
