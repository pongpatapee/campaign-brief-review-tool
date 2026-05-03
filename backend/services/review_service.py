from langchain_core.language_models import BaseChatModel

from prompts.review import REVIEW_PROMPT
from schema.brief import RawCampaignBrief
from schema.review import CampaignReview


class ReviewService:
    def __init__(self, llm: BaseChatModel):
        self._llm = llm

    def run(self, brief: RawCampaignBrief) -> CampaignReview:
        chain = REVIEW_PROMPT | self._llm.with_structured_output(CampaignReview)
        return chain.invoke({"content": brief.content})
