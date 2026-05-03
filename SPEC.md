# SPEC: AI Campaign Brief Reviewer

## Overview

Web app: user pastes ad campaign brief → LLM reviews → structured output (score, weaknesses, improvements).

---

## Backend Structure

```
backend/
├── main.py                  # FastAPI app init, router include, CORS
├── config.py                # Pydantic Settings (API keys, model name, etc.)
├── router/
│   └── review.py            # POST /api/review endpoint
├── services/
│   └── review_service.py    # LangChain chain, prompt, LLM call
└── schema/
    ├── brief.py             # RawCampaignBrief input model
    └── review.py            # CampaignReview output model
```

## Frontend Structure

```
frontend/src/
├── App.tsx
├── components/
│   ├── BriefInput.tsx       # textarea + submit button
│   └── ReviewOutput.tsx     # score, weaknesses, suggestions display
└── api/
    └── reviewApi.ts         # axios wrapper for POST /api/review
```

---

## Schemas

**Input** — `RawCampaignBrief`
```python
content: str
```

**Output** — `CampaignReview`
```python
score: int          # 1–10
justification: str  # one sentence
weaknesses: list[str]
suggestions: list[str]
```

**Config** (pydantic-settings, loaded from `.env`)
```python
gemini_api_key: str
model_name: str = "gemini-2.0-flash"
```

---

## API

```
POST /api/review
  Body:   RawCampaignBrief
  Return: CampaignReview
```

---

## LLM Design

- Primary provider: **Gemini** via `langchain-google-genai`
- Swappable via dependency injection: `router/review.py` receives an LLM instance injected by FastAPI `Depends`
- `services/review_service.py` exposes `get_llm()` factory — swap provider by changing factory only
- Chain: `prompt | llm.with_structured_output(CampaignReview)`

```
get_llm() → ChatGoogleGenerativeAI(model, api_key)
              └── injected into router via Depends
                       └── passed to review_service.run(brief, llm)
```

---

## Phases

### Phase 1 — Backend skeleton
- `config.py` with pydantic-settings, `.env` loading
- `schema/brief.py` and `schema/review.py` models
- `router/review.py` stub returning hardcoded `CampaignReview`
- `main.py` wires router + CORS middleware

### Phase 2 — LLM integration
- Add `langchain`, `langchain-google-genai` deps to `pyproject.toml`
- `services/review_service.py`: prompt template + `with_structured_output` chain
- `get_llm()` factory using config; injected via `Depends`
- Router calls service, returns real `CampaignReview`

### Phase 3 — Frontend
- Install `axios`
- `api/reviewApi.ts`: POST to `/api/review`, typed request/response
- `BriefInput.tsx`: textarea + submit, loading state
- `ReviewOutput.tsx`: render score + justification, weaknesses list, suggestions list
- Wire `App.tsx`: input → API call → display

### Phase 4 — Polish + integration
- Error handling: empty input validation (frontend + backend)
- API error states surfaced in UI
- CORS validated end-to-end
- Manual smoke test full flow
