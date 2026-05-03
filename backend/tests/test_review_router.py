import pytest
from fastapi.testclient import TestClient

from main import app
from schema.brief import RawCampaignBrief
from schema.review import CampaignReview
from dependencies import get_review_service

FAKE_REVIEW = CampaignReview(
    score=8,
    justification="Strong brief with clear objectives.",
    weaknesses=["Budget unspecified"],
    suggestions=["Add budget range"],
)


class FakeReviewService:
    def run(self, _brief: RawCampaignBrief) -> CampaignReview:
        return FAKE_REVIEW


@pytest.fixture(autouse=True)
def override_service():
    app.dependency_overrides[get_review_service] = lambda: FakeReviewService()
    yield
    app.dependency_overrides.clear()


def test_review_endpoint_returns_200_with_campaign_review():
    client = TestClient(app)
    response = client.post("/api/review", json={"content": "Test campaign brief."})

    assert response.status_code == 200
    data = response.json()
    assert data["score"] == FAKE_REVIEW.score
    assert data["justification"] == FAKE_REVIEW.justification
    assert data["weaknesses"] == FAKE_REVIEW.weaknesses
    assert data["suggestions"] == FAKE_REVIEW.suggestions
