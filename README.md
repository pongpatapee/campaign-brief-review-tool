# Campaign Brief Review Tool

AI-powered reviewer for ad campaign briefs. Paste a brief, get a structured LLM critique: quality score, weaknesses, and actionable improvements.

## What it does

1. User pastes raw campaign brief into textarea
2. Backend sends brief to Gemini via LangChain
3. LLM returns structured review:
   - **Score** (1–10) with one-sentence justification
   - **Weaknesses** — missing or vague sections
   - **Suggestions** — specific improvements

## Stack

| Layer | Tech |
|-------|------|
| Frontend | React 19 + TypeScript + Vite |
| Backend | FastAPI + Python 3.12 |
| LLM | Gemini 2.5 Flash via LangChain |

## Project structure

```
├── backend/
│   ├── main.py                  # FastAPI app, CORS, router mount
│   ├── config.py                # Pydantic Settings (.env loading)
│   ├── router/review.py         # POST /api/review
│   ├── services/review_service.py  # LangChain chain
│   ├── prompts/review.py        # Prompt template
│   └── schema/                  # Input/output Pydantic models
└── frontend/
    └── src/
        ├── api/reviewApi.ts     # Axios wrapper
        ├── components/
        │   ├── BriefInput.tsx   # Textarea + submit
        │   └── ReviewOutput.tsx # Score, weaknesses, suggestions
        └── pages/CampaignReviewPage.tsx
```

## Setup

### Backend

```bash
cd backend
cp .env.example .env   # add your GOOGLE_API_KEY
uv sync
uv run uvicorn main:app --reload
```

`.env` requires:
```
LLM_API_KEY=your_google_api_key
MODEL_NAME=gemini-2.5-flash   # optional, this is the default
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:5173`, proxies API calls to backend at `http://localhost:8000`.

## API

```
POST /api/review
Content-Type: application/json

{ "content": "<raw brief text>" }
```

Response:
```json
{
  "score": 7,
  "justification": "Brief has clear objectives but lacks audience detail.",
  "weaknesses": ["Target audience is vague", "No KPIs defined"],
  "suggestions": ["Add demographic targeting parameters", "Define success metrics"]
}
```

## Tests

```bash
cd backend
uv run pytest
```
