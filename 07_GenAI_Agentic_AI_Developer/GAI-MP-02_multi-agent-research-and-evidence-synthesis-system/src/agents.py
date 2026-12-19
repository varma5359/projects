import os
from src.models import ResearchBrief, ResearchPlan, ResearchReport
from src.observability import log_event

PROMPT_VERSION = "northstar-research-v1"

def create_research_plan(brief: ResearchBrief) -> ResearchPlan:
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI
        from langchain_core.prompts import ChatPromptTemplate
        prompt=ChatPromptTemplate.from_messages([
            ("system","Create a concise, bounded research plan. Respect allowed/excluded domains and dates. Return only a structured plan."),
            ("human","Research brief: {brief}")
        ])
        model=ChatOpenAI(model=os.getenv("CHAT_MODEL","gpt-4o-mini"),temperature=0).with_structured_output(ResearchPlan)
        result=(prompt|model).invoke({"brief":brief.model_dump_json()})
        log_event("research_plan_created", prompt_version=PROMPT_VERSION, model=os.getenv("CHAT_MODEL","gpt-4o-mini"))
        return result
    return ResearchPlan(search_queries=[brief.question],
        scope_note=f"Research {brief.geography} within {brief.date_from} to {brief.date_to}.",
        stop_conditions=["Stop at source budget","Stop when evidence is insufficient","Never use excluded domains"])

def synthesize_report(brief: ResearchBrief, claims: list[dict], assessments: list[dict]) -> ResearchReport:
    supported=[claim for claim in claims if any(
        item["claim_id"]==claim["claim_id"] and item["status"]=="supported" for item in assessments)]
    if os.getenv("OPENAI_API_KEY") and supported:
        from langchain_openai import ChatOpenAI
        from langchain_core.prompts import ChatPromptTemplate
        prompt=ChatPromptTemplate.from_messages([
            ("system","Write a concise research draft using only supported claims. Cite claim IDs in every factual paragraph. Do not add external facts."),
            ("human","Brief: {brief}\nSupported evidence: {claims}")
        ])
        model=ChatOpenAI(model=os.getenv("CHAT_MODEL","gpt-4o-mini"),temperature=0)
        response=model.invoke(prompt.format_messages(brief=brief.question,claims=supported))
        usage=getattr(response,"usage_metadata",None) or response.response_metadata.get("token_usage",{})
        log_event("report_synthesized",prompt_version=PROMPT_VERSION,
            model=os.getenv("CHAT_MODEL","gpt-4o-mini"),
            input_tokens=usage.get("input_tokens",usage.get("prompt_tokens")),
            output_tokens=usage.get("output_tokens",usage.get("completion_tokens")),
            total_tokens=usage.get("total_tokens"))
        text=response.content
        paragraphs=[part.strip() for part in str(text).split("\n") if part.strip()]
        claim_ids=[item["claim_id"] for item in supported]
        verified_paragraphs=[part for part in paragraphs if any(claim_id in part for claim_id in claim_ids)]
        if len(verified_paragraphs) != len(paragraphs):
            log_event("unverified_report_paragraphs_dropped", dropped=len(paragraphs)-len(verified_paragraphs), prompt_version=PROMPT_VERSION)
        paragraphs=verified_paragraphs
    else:
        paragraphs=[f'{item["text"]} [Evidence: {item["claim_id"]}; source: {item["source_id"]}]'
                    for item in supported]
    return ResearchReport(title=f"Research brief: {brief.question[:80]}",
        paragraphs=paragraphs,evidence_claim_ids=[item["claim_id"] for item in supported],
        limitations=["Synthetic source registry only","Draft requires human review",
                     "Unsupported claims are excluded"])

def choose_search_queries(question: str) -> list[str]:
    """Use an LLM function call to select a bounded search query; caller enforces policy."""
    if not os.getenv("OPENAI_API_KEY"):
        return [question]
    from langchain_openai import ChatOpenAI
    tool_schema = {
        "name": "search_sources",
        "description": "Search the approved research source registry for evidence relevant to a research question.",
        "parameters": {"type": "object", "properties": {
            "query": {"type": "string", "description": "A focused source-search query"}
        }, "required": ["query"]}
    }
    model = ChatOpenAI(model=os.getenv("CHAT_MODEL", "gpt-4o-mini"), temperature=0)
    response = model.bind_tools([tool_schema], tool_choice="auto").invoke(
        [("system", "Choose one focused search query by calling search_sources. Do not set source permissions."),
         ("human", question)]
    )
    usage=getattr(response,"usage_metadata",None) or response.response_metadata.get("token_usage",{})
    log_event("research_tool_choice",prompt_version=PROMPT_VERSION,
        model=os.getenv("CHAT_MODEL","gpt-4o-mini"),total_tokens=usage.get("total_tokens"))
    queries = [call["args"].get("query", "").strip() for call in response.tool_calls]
    return [query for query in queries[:3] if query] or [question]
