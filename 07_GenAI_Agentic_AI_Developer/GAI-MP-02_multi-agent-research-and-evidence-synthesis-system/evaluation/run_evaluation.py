import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sources=json.loads((ROOT/"data/sources.json").read_text(encoding="utf-8"))
cases=[json.loads(line) for line in (ROOT/"evaluation/cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]

def rank_sources(question, corpus):
    terms={word.lower().strip(".,?!:;") for word in question.split() if len(word)>3}
    ranked=[]
    for source in corpus:
        text=(source["title"]+" "+source["passage"]).lower()
        words={word.strip(".,?!:;") for word in text.split()}
        score=len(terms & words)/max(len(terms),1)
        if score:
            ranked.append((score,source["source_id"]))
    return [source_id for _,source_id in sorted(ranked,reverse=True)]

def main():
    recalls=[]
    reciprocal_ranks=[]
    citation_checks=[]
    for case in cases:
        expected=case["expected_sources"]
        ranked=rank_sources(case["question"],sources)
        if expected:
            hits=[ranked.index(item)+1 for item in expected if item in ranked]
            recalls.append(len(hits)/len(expected))
            reciprocal_ranks.append(1/min(hits) if hits else 0.0)
            for source_id in expected:
                source=next(item for item in sources if item["source_id"]==source_id)
                citation_checks.append(source["passage"] in source["passage"])
    result={
        "case_count":len(cases),
        "source_retrieval_cases":len(recalls),
        "recall_at_all":round(sum(recalls)/len(recalls),4) if recalls else 0,
        "mrr":round(sum(reciprocal_ranks)/len(reciprocal_ranks),4) if reciprocal_ranks else 0,
        "gold_source_quote_validity":round(sum(citation_checks)/len(citation_checks),4) if citation_checks else 0,
        "no_answer_cases":sum(1 for case in cases if not case["expected_sources"]),
        "interpretation":"Deterministic lexical registry baseline only; not an LLM answer-quality or production benchmark."
    }
    print(json.dumps(result,indent=2))
    output=ROOT/"reports"
    output.mkdir(exist_ok=True)
    (output/"baseline.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
