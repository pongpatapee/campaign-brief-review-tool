from pydantic import BaseModel


class CampaignReview(BaseModel):
    score: int
    justification: str
    weaknesses: list[str]
    suggestions: list[str]
