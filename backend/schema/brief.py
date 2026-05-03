from pydantic import BaseModel


class RawCampaignBrief(BaseModel):
    content: str
