import type { CampaignReview } from '../api/reviewApi';

interface Props {
  review: CampaignReview;
}

function scoreClass(score: number) {
  if (score >= 8) return 'score-high';
  if (score >= 5) return 'score-mid';
  return 'score-low';
}

function scoreLabel(score: number) {
  if (score >= 8) return 'Strong';
  if (score >= 5) return 'Needs Work';
  return 'Weak';
}

export default function ReviewOutput({ review }: Props) {
  return (
    <div className="review-output">
      <div className="score-block">
        <div className="score-badge">
          <span className={`score-num ${scoreClass(review.score)}`}>{review.score}</span>
          <span className="score-denom">/10</span>
        </div>
        <span className="score-label">{scoreLabel(review.score)}</span>
      </div>

      <p className="justification">{review.justification}</p>

      <div className="review-section weaknesses">
        <h3>Weaknesses</h3>
        <ul>
          {review.weaknesses.map((w, i) => <li key={i}>{w}</li>)}
        </ul>
      </div>

      <div className="review-section suggestions">
        <h3>Suggestions</h3>
        <ul>
          {review.suggestions.map((s, i) => <li key={i}>{s}</li>)}
        </ul>
      </div>
    </div>
  );
}
