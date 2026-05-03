from fastapi import APIRouter

from schema.brief import RawCampaignBrief
from schema.review import CampaignReview

router = APIRouter()


@router.post("/review", response_model=CampaignReview)
async def review_brief(_brief: RawCampaignBrief) -> CampaignReview:
    return CampaignReview(
        score=7,
        justification="Stub response — LLM integration pending.",
        weaknesses=["Target audience is vague", "No budget range specified"],
        suggestions=["Define target demographics", "Include campaign budget and timeline"],
    )
