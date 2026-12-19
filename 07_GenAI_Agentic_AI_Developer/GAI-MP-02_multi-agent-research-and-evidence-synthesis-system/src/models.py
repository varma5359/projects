from pydantic import BaseModel, Field, HttpUrl

class ResearchBrief(BaseModel):
    question: str = Field(min_length=10, max_length=1000)
    geography: str = "Global"
    date_from: str = "2025-01-01"
    date_to: str = "2026-12-31"
    allowed_domains: list[str] = Field(default_factory=list)
    excluded_domains: list[str] = Field(default_factory=list)
    required_sections: list[str] = Field(default_factory=lambda:["Executive summary","Evidence","Limitations"])
    max_sources: int = Field(default=8, ge=1, le=20)

class ResearchPlan(BaseModel):
    search_queries: list[str]
    scope_note: str
    stop_conditions: list[str]

class SourceRecord(BaseModel):
    source_id: str
    url: str
    title: str
    publisher: str
    publication_date: str
    accessed_at: str
    passage: str

class EvidenceClaim(BaseModel):
    claim_id: str
    text: str
    source_id: str
    source_url: str
    source_title: str
    publisher: str = ""
    publication_date: str = ""
    accessed_at: str = ""
    quote: str

class ClaimAssessment(BaseModel):
    claim_id: str
    status: str
    explanation: str

class ResearchReport(BaseModel):
    title: str
    paragraphs: list[str]
    evidence_claim_ids: list[str]
    limitations: list[str]
    status: str = "pending_review"
