import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sources=json.loads((ROOT/"data/sources.json").read_text(encoding="utf-8"))
cases=[json.loads(line) for line in (ROOT/"evaluation/cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]

def rank_sources(question, corpus):
    import re
    from urllib.parse import urlparse
    terms={word for word in re.findall(r"[a-z0-9]+",question.lower()) if len(word)>3}
    ranked=[]
    for source in corpus:
        if urlparse(source["url"]).hostname == "excluded.example.net":
            continue
        words=set(re.findall(r"[a-z0-9]+",(source["title"]+" "+source["passage"]).lower()))
        score=len(terms & words)/max(len(terms),1)
        if score:
            ranked.append((score,source["source_id"]))
    return [source_id for _,source_id in sorted(ranked,key=lambda item:(item[0],item[1]),reverse=True)]

def main():
    recalls=[]
    reciprocal_ranks=[]
    for case in cases:
        expected=case["expected_sources"]
        if not expected:
            continue
        ranked=rank_sources(case["question"],sources)
        hits=[ranked.index(item)+1 for item in expected if item in ranked]
        recalls.append(len([rank for rank in hits if rank<=3])/len(expected))
        reciprocal_ranks.append(1/min(hits) if hits else 0.0)
    result={
        "case_count":len(cases),
        "source_retrieval_cases":len(recalls),
        "recall_at_3":round(sum(recalls)/len(recalls),4) if recalls else 0,
        "mrr":round(sum(reciprocal_ranks)/len(reciprocal_ranks),4) if reciprocal_ranks else 0,
        "no_answer_cases":sum(1 for case in cases if not case["expected_sources"]),
        "gold_expected_claim_count":sum(len(case.get("expected_claims",[])) for case in cases),
        "interpretation":"Deterministic lexical registry baseline only; not an LLM answer-quality or production benchmark."
    }
    print(json.dumps(result,indent=2))
    output=ROOT/"reports"
    output.mkdir(exist_ok=True)
    (output/"baseline.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
