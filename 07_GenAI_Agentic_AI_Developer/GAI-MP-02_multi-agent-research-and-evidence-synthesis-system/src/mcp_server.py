import json
import re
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
    terms={word for word in re.findall(r"[a-z0-9]+",query.lower()) if len(word)>3}
    matches=[]
    for source in read_sources():
        if permitted(source,allowed_domains,excluded_domains,date_from,date_to):
            text=(source["title"]+" "+source["passage"]).lower()
            words=set(re.findall(r"[a-z0-9]+",text))
            if not terms or terms.intersection(words):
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
def extract_claims(source: dict) -> list[dict]:
    """Extract traceable sentence-level claims from one opened source passage."""
    passage = source["passage"]
    for marker in ("!", "?", "."):
        passage = passage.replace(marker + " ", marker + "\\n")
    sentences = [part.strip() for part in passage.splitlines() if len(part.strip()) > 30]
    return [{
        "claim_id": f'{source["source_id"]}-C{index + 1}',
        "text": sentence,
        "source_id": source["source_id"],
        "source_url": source["url"],
        "source_title": source["title"],
        "publisher": source.get("publisher", "Unknown"),
        "publication_date": source.get("publication_date", ""),
        "accessed_at": source.get("accessed_at", ""),
        "quote": sentence
    } for index, sentence in enumerate(sentences)]

@mcp.tool()
def compare_claims(claims: list[dict], sources: list[dict]) -> list[dict]:
    """Verify exact quote support and flag simple opposite-direction claim conflicts."""
    source_map={source["source_id"]:source for source in sources}
    assessments=[]
    positive={"increased","rose","grew","improved","higher"}
    negative={"decreased","fell","declined","worsened","lower"}
    for claim in claims:
        source=source_map.get(claim["source_id"])
        supported=bool(source and claim["quote"] and claim["quote"] in source["passage"])
        status="supported" if supported else "unsupported"
        explanation="Exact quote matched its registered source." if supported else "Quote did not match the source passage."
        words=set(claim["text"].lower().split())
        for other in claims:
            if other["claim_id"]==claim["claim_id"]:
                continue
            other_words=set(other["text"].lower().split())
            overlap=words.intersection(other_words)-positive-negative
            opposite=((words & positive and other_words & negative) or
                      (words & negative and other_words & positive))
            if len(overlap)>=3 and opposite:
                status="conflicting"
                explanation="Potential opposite-direction claims share key terms; human review is required."
                break
        assessments.append({"claim_id":claim["claim_id"],"status":status,"explanation":explanation})
    return assessments

@mcp.tool()
def calculate_source_coverage(expected_topics: list[str], source_passages: list[str]) -> dict:
    """Calculate deterministic topic coverage over gathered passages."""
    text=set(re.findall(r"[a-z0-9]+"," ".join(source_passages).lower()))
    covered=[]
    for topic in expected_topics:
        terms={word for word in re.findall(r"[a-z0-9]+",topic.lower()) if len(word)>3}
        if terms and len(terms.intersection(text))/len(terms)>=0.5:
            covered.append(topic)
    return {"covered":covered,"missing":[topic for topic in expected_topics if topic not in covered],
            "coverage":len(covered)/max(len(expected_topics),1)}

if __name__=="__main__":
    mcp.run()
