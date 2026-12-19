from typing import Literal
from pydantic import BaseModel, Field

class UserContext(BaseModel):
    user_id: str
    department: str
    groups: list[str] = Field(default_factory=list)
    clearance: Literal["public", "internal", "confidential", "restricted"] = "public"

class QuestionRequest(BaseModel):
    question: str = Field(min_length=4, max_length=1200)
    user: UserContext

class Citation(BaseModel):
    document_id: str
    title: str
    version: str
    page: int | None = None
    section: str | None = None
    quote: str

class GroundedAnswer(BaseModel):
    answer: str
    citations: list[Citation] = Field(default_factory=list)
    abstain: bool = False
    confidence_rationale: str
    mode: Literal["llm", "extractive", "abstain"]

class RetrievedChunk(BaseModel):
    chunk_id: str
    document_id: str
    title: str
    version: str
    department: str
    classification: str
    groups: list[str] = Field(default_factory=list)
    page: int | None = None
    section: str | None = None
    text: str
    score: float = 0.0
