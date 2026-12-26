from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=3, examples=["What can we offer a high-risk customer with 18 months tenure?"])


class Source(BaseModel):
    source: str
    section: str
    score: float
    text: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]
