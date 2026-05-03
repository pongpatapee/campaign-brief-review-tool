# Requirements
Build an internal AI-powered ad campaign brief reviewer.
Magnite's sales team frequently writes ad campaign briefs before pitching to publishers. These briefs are often inconsistent in quality. Build a web app where a user can:

Paste in a raw campaign brief via a text area
Click a button to review it using an LLM
See a structured review that includes:

An overall quality score (1–10) with a one sentence justification
A list of missing or weak sections (e.g. "Target audience is vague")
A list of specific, actionable suggestions to improve the brief



No database needed. No styling required. The output should be clearly readable.


## Techstack
- React frontend
- Fastapi backend
- LangChain LLM tooling

## Entities
- RawCampaignBrief
    - content

- CampaignReview
    - Score
    - List[weaknesses]
    - List[Actionitems/Improvements]

---
- Prompt
- LLM Model
- Config
