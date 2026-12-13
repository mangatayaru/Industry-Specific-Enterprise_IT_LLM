#!/usr/bin/env python3
"""Evaluate retrieval only against the draft labeled research questions. No LLM is loaded."""
import argparse, csv, json, time
from pathlib import Path
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

ROOT=Path(__file__).resolve().parents[2]
DEFAULT_Q=ROOT/"research_extension"/"data"/"expanded_evaluation_questions_draft.csv"
INDEX=ROOT/"artifacts"/"vector_index"/"knowledge.faiss"
CHUNKS=ROOT/"artifacts"/"vector_index"/"chunks.json"
EMBED_MODEL="sentence-transformers/all-MiniLM-L6-v2"

def main():
 p=argparse.ArgumentParser();p.add_argument("--questions",default=str(DEFAULT_Q));p.add_argument("--top-k",type=int,default=3);p.add_argument("--output",default=str(ROOT/"artifacts"/"research_extension"/"retrieval_results.csv"));a=p.parse_args()
 if a.top_k < 3: raise SystemExit("top-k must be at least 3 to calculate Hit@3")
 if not INDEX.exists() or not CHUNKS.exists(): raise SystemExit("Build the vector index first: python src/build_index.py")
 qs=list(csv.DictReader(open(a.questions,encoding="utf-8-sig")))
 index=faiss.read_index(str(INDEX)); chunks=json.loads(CHUNKS.read_text(encoding="utf-8")); model=SentenceTransformer(EMBED_MODEL)
 rows=[]
 for q in qs:
  start=time.perf_counter();vec=model.encode([q["question"]],normalize_embeddings=True,convert_to_numpy=True).astype("float32");scores,ids=index.search(vec,a.top_k);elapsed=time.perf_counter()-start
  retrieved=[chunks[int(i)]["id"] for i in ids[0] if int(i)>=0]; expected=q["expected_source"]
  ranks=[i+1 for i,x in enumerate(retrieved) if x==expected]
  hit1=int(bool(ranks) and ranks[0]==1);hit3=int(bool(ranks) and ranks[0]<=3);mrr=1/ranks[0] if ranks else 0.0
  rows.append({"question_id":q["question_id"],"question":q["question"],"expected_source":expected,"retrieved_ids":";".join(retrieved),"hit_at_1":hit1,"hit_at_3":hit3,"mrr":mrr,"retrieval_latency_seconds":elapsed,"dataset_origin":q.get("dataset_origin","unknown"),"review_status":q.get("review_status","unknown")})
 out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True)
 with out.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
 n=len(rows);print(f"Questions: {n}; Hit@1: {sum(r['hit_at_1'] for r in rows)/n:.3f}; Hit@3: {sum(r['hit_at_3'] for r in rows)/n:.3f}; MRR: {sum(r['mrr'] for r in rows)/n:.3f}; mean retrieval latency: {sum(r['retrieval_latency_seconds'] for r in rows)/n:.4f}s")
 print("Output:",out)
 print("Reminder: these draft synthetic questions must be reviewed before reporting as final research evidence.")
if __name__=="__main__":main()
