import { useState } from 'react';
import BriefInput from '../components/BriefInput';
import ReviewOutput from '../components/ReviewOutput';
import { reviewBrief, type CampaignReview } from '../api/reviewApi';

export default function CampaignReviewPage() {
  const [review, setReview] = useState<CampaignReview | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(content: string) {
    setLoading(true);
    setError(null);
    setReview(null);
    try {
      const result = await reviewBrief(content);
      setReview(result);
    } catch {
      setError('Failed to review brief. Is the backend running?');
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page">
      <header className="page-header">
        <h1>Campaign Brief Reviewer</h1>
        <p className="page-tagline">Paste a campaign brief and get an AI-powered score, weaknesses, and suggestions.</p>
      </header>
      <BriefInput onSubmit={handleSubmit} loading={loading} />
      {error && <p className="error-msg">{error}</p>}
      {review && <ReviewOutput review={review} />}
    </div>
  );
}
