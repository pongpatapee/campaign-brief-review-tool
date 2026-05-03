from fastapi import Depends
from langchain_core.language_models import BaseChatModel
from langchain_google_genai import ChatGoogleGenerativeAI

from config import settings
from services.review_service import ReviewService


def get_llm() -> BaseChatModel:
    return ChatGoogleGenerativeAI(
        model=settings.model_name,
        google_api_key=settings.llm_api_key,
    )


def get_review_service(llm: BaseChatModel = Depends(get_llm)) -> ReviewService:
    return ReviewService(llm)
