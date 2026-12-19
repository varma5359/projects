import json
from datetime import datetime, timezone
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from src.config import CORPUS

mcp=FastMCP("Northstar Approved Research Sources")

def read_sources():
    return json.loads(CORPUS.read_text(encoding="utf-8"))

def permitted(source, allowed_domains, excluded_domains, date_from, date_to):
    domain=source["url"].split("/")[2].lower()
    if any(domain==item.lower() or domain.endswith("."+item.lower()) for item in excluded_domains):
        return False
    if allowed_domains and not any(domain==item.lower() or domain.endswith("."+item.lower()) for item in allowed_domains):
        return False
    return date_from <= source["publication_date"] <= date_to

@mcp.tool()
def search_sources(query: str, allowed_domains: list[str], excluded_domains: list[str],
                   date_from: str, date_to: str, max_sources: int=8) -> list[dict]:
    """Search approved registry sources within the caller's domain and publication-date scope."""
    terms={word.lower() for word in query.split() if len(word)>3}
    matches=[]
    for source in read_sources():
        if permitted(source,allowed_domains,excluded_domains,date_from,date_to):
            text=(source["title"]+" "+source["passage"]).lower()
            if not terms or terms.intersection(text.split()):
                matches.append({**source,"accessed_at":datetime.now(timezone.utc).isoformat()})
    return matches[:max_sources]

@mcp.tool()
def open_source(source_id: str, allowed_domains: list[str], excluded_domains: list[str],
                date_from: str, date_to: str) -> dict:
    """Open a source only if it still satisfies the research brief's source policy."""
    for source in read_sources():
        if source["source_id"]==source_id and permitted(source,allowed_domains,excluded_domains,date_from,date_to):
            return {**source,"accessed_at":datetime.now(timezone.utc).isoformat()}
    return {"error":"Source is outside the permitted scope or was not found."}

@mcp.tool()
def calculate_source_coverage(expected_topics: list[str], source_passages: list[str]) -> dict:
    """Calculate deterministic topic coverage over gathered passages."""
    text=" ".join(source_passages).lower()
    covered=[topic for topic in expected_topics if topic.lower() in text]
    return {"covered":covered,"missing":[topic for topic in expected_topics if topic not in covered],
            "coverage":len(covered)/max(len(expected_topics),1)}

if __name__=="__main__":
    mcp.run()
