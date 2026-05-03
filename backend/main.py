from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from router.review import router as review_router

app = FastAPI(title="Campaign Brief Reviewer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(review_router, prefix="/api")
