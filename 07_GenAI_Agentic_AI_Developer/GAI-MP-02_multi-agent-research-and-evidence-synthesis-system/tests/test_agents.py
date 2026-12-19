from src.agents import create_research_plan
from src.models import ResearchBrief

def test_offline_plan_respects_brief_scope(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY",raising=False)
    brief=ResearchBrief(question="What are the grid connection barriers in renewable energy?",
        geography="Europe",date_from="2026-01-01",date_to="2026-12-31",
        allowed_domains=["research.example.org"])
    plan=create_research_plan(brief)
    assert plan.search_queries
    assert "Europe" in plan.scope_note
