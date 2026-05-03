import axios from 'axios';

export interface CampaignReview {
  score: number;
  justification: string;
  weaknesses: string[];
  suggestions: string[];
}

export async function reviewBrief(content: string): Promise<CampaignReview> {
  const response = await axios.post<CampaignReview>('http://localhost:8000/api/review', { content });
  return response.data;
}
