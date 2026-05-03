import type { CampaignReview } from '../api/reviewApi';

interface Props {
  review: CampaignReview;
}

export default function ReviewOutput({ review }: Props) {
  return (
    <div>
      <h2>Score: {review.score}/10</h2>
      <p>{review.justification}</p>

      <h3>Weaknesses</h3>
      <ul>
        {review.weaknesses.map((w, i) => <li key={i}>{w}</li>)}
      </ul>

      <h3>Suggestions</h3>
      <ul>
        {review.suggestions.map((s, i) => <li key={i}>{s}</li>)}
      </ul>
    </div>
  );
}
