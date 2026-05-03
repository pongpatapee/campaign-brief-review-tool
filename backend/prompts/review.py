from langchain_core.prompts import ChatPromptTemplate

REVIEW_PROMPT = ChatPromptTemplate.from_template(
    """You are an expert ad campaign strategist reviewing a campaign brief for quality and completeness.

Analyze the following campaign brief and provide a structured review.

<brief>
{content}
</brief>

Evaluate and return:
- score: overall quality score from 1 to 10
- justification: one sentence explaining the score
- weaknesses: list of missing or weak sections (e.g. "Target audience is vague")
- suggestions: list of specific, actionable improvements"""
)
