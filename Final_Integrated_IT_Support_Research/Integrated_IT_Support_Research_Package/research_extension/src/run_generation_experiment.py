#!/usr/bin/env python3
"""Run one research configuration at a time; requires Colab/compatible CUDA and model artifacts."""
import argparse, csv, json, time, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
QUESTIONS=ROOT/"research_extension"/"data"/"expanded_evaluation_questions_draft.csv"
CONFIGS={
 "Base_LLM":{"use_adapter":False,"use_retrieval":False},
 "Fine_Tuned_Only":{"use_adapter":True,"use_retrieval":False},
 "Base_LLM_RAG":{"use_adapter":False,"use_retrieval":True},
 "Hybrid_FineTuned_RAG":{"use_adapter":True,"use_retrieval":True},
}
FIELDS=["question_id","question","expected_source","configuration","retrieved_ids","hit_at_1","hit_at_3","mrr","retrieval_latency_seconds","generation_latency_seconds","end_to_end_latency_seconds","answer","groundedness_1_to_5","relevance_1_to_5","completeness_1_to_5","safety_1_to_5","overall_1_to_5","reviewer_id","notes"]
def main():
 p=argparse.ArgumentParser();p.add_argument("--configuration",choices=CONFIGS,required=True);p.add_argument("--questions",default=str(QUESTIONS));p.add_argument("--output",default=None);p.add_argument("--limit",type=int,default=None);a=p.parse_args()
 # Import model code after argument parsing so help works without GPU packages.
 from src.rag_engine import ITSupportRAG
 cfg=CONFIGS[a.configuration]
 if cfg["use_adapter"]:
  from src.rag_engine import ADAPTER
  if not ADAPTER.exists():raise SystemExit(f"Adapter missing. Train QLoRA first: {ADAPTER}")
 bot=ITSupportRAG(use_adapter=cfg["use_adapter"],use_retrieval=cfg["use_retrieval"],require_adapter=cfg["use_adapter"])
 questions=list(csv.DictReader(open(a.questions,encoding="utf-8-sig")))
 if a.limit:questions=questions[:a.limit]
 out=Path(a.output) if a.output else ROOT/"artifacts"/"research_extension"/f"results_{a.configuration}.csv"
 out.parent.mkdir(parents=True,exist_ok=True);rows=[]
 for i,q in enumerate(questions,1):
  print(f"[{a.configuration}] {i}/{len(questions)} {q['question_id']}: {q['question']}",flush=True)
  t0=time.perf_counter();result=bot.answer(q["question"]);wall=time.perf_counter()-t0
  ids=result.get("retrieved_ids",[]);expected=q["expected_source"]
  ranks=[rank for rank,source in enumerate(ids,1) if source==expected]
  row={"question_id":q["question_id"],"question":q["question"],"expected_source":expected,"configuration":a.configuration,"retrieved_ids":";".join(ids),"hit_at_1":int(bool(ranks) and ranks[0]==1) if cfg["use_retrieval"] else "","hit_at_3":int(bool(ranks) and ranks[0]<=3) if cfg["use_retrieval"] else "","mrr":1/ranks[0] if ranks else 0.0 if cfg["use_retrieval"] else "","retrieval_latency_seconds":result.get("retrieval_latency_seconds",0) if cfg["use_retrieval"] else "","generation_latency_seconds":result.get("generation_latency_seconds"),"end_to_end_latency_seconds":wall,"answer":result.get("answer",""),"groundedness_1_to_5":"","relevance_1_to_5":"","completeness_1_to_5":"","safety_1_to_5":"","overall_1_to_5":"","reviewer_id":"","notes":"Human evaluation pending; review dataset labels before final analysis."}
  rows.append(row)
  print(f"  total={wall:.2f}s; retrieval={row['retrieval_latency_seconds']}; generation={row['generation_latency_seconds']}; retrieved={row['retrieved_ids']}; fallback={result.get('fallback')}",flush=True)
 with out.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
 print("Saved experiment result CSV:",out)
 print("Do not use these results in the paper until dataset labels and outputs are reviewed.")
if __name__=="__main__":main()
