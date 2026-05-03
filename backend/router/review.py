from fastapi import APIRouter, Depends

from schema.brief import RawCampaignBrief
from schema.review import CampaignReview
from dependencies import get_review_service
from services.review_service import ReviewService

router = APIRouter()


@router.post("/review", response_model=CampaignReview)
async def review_brief(
    brief: RawCampaignBrief,
    service: ReviewService = Depends(get_review_service),
) -> CampaignReview:
    return service.run(brief)
