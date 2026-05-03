from unittest.mock import MagicMock

from schema.brief import RawCampaignBrief
from schema.review import CampaignReview
from services.review_service import ReviewService

EXPECTED = CampaignReview(
    score=7,
    justification="Decent brief but missing key details.",
    weaknesses=["No target audience defined"],
    suggestions=["Define target demographics"],
)


def test_run_invokes_chain_with_brief_content_and_returns_review():
    mock_structured_chain = MagicMock(return_value=EXPECTED)
    mock_llm = MagicMock()
    mock_llm.with_structured_output.return_value = mock_structured_chain

    service = ReviewService(mock_llm)
    result = service.run(RawCampaignBrief(content="Campaign targeting young adults."))

    mock_llm.with_structured_output.assert_called_once_with(CampaignReview)
    assert result == EXPECTED
