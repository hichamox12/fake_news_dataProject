# Fake News + Deepfake Detection (FastAPI Monolith + MongoDB)

This starter repo gives you:
- **FastAPI monolith** (one backend service)
- **MongoDB** for storing articles, media metadata, and model results
- Pluggable **news ingestion adapters** (NewsAPI, GDELT, Google Fact Check Tools)
- A **router** that decides whether to use the text model or the media model
- A ready-to-run **VS Code** friendly structure

## 1) Run MongoDB
```bash
docker compose up -d
```

## 2) Create venv + install deps
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## 3) Configure environment
Copy `.env.example` -> `.env` and fill what you have (you can start without API keys).
```bash
copy .env.example .env   # Windows
# or
cp .env.example .env     # macOS/Linux
```

## 4) Run API
```bash
uvicorn app.main:app --reload
```

Open: http://127.0.0.1:8000/docs

## API Quick Tour
- `POST /api/v1/ingest/news` : fetch latest articles from a provider and store in MongoDB
- `POST /api/v1/analyze` : analyze *text* (routes to text model)
- `POST /api/v1/analyze/image` : analyze an image (routes to media model)
- `GET /api/v1/articles` : list stored articles
- `GET /api/v1/articles/{id}` : read a single article

## Notes
- For **deepfake/video** detection, an LLM alone is usually not enough; you typically run a specialized CV model.
  This repo includes a stub integration point for a dedicated deepfake model service.
