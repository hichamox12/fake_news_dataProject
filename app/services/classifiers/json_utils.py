import json

def safe_json_loads(raw: str) -> dict:
    """
    Try to parse JSON even if the model adds extra text.
    """
    if not raw or not raw.strip():
        raise ValueError("Empty response from model (no JSON).")

    raw = raw.strip()

    # Direct JSON
    try:
        return json.loads(raw)
    except Exception:
        pass

    # Extract first {...} block
    start = raw.find("{")
    end = raw.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError(f"Model did not return JSON. Raw:\n{raw[:500]}")

    candidate = raw[start:end+1]
    return json.loads(candidate)
