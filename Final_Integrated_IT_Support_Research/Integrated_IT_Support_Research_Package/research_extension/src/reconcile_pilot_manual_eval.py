#!/usr/bin/env python3
"""Recompute descriptive pilot aggregates from the supplied item-level scores."""
from pathlib import Path
import argparse
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
DEFAULT=ROOT/"research_extension"/"data"/"pilot_evidence"/"IT_Support_LLM_Manual_Human_Evaluation_Scores.csv"
OUT=ROOT/"artifacts"/"research_extension"/"pilot_reconciliation"
COLS={
 "Base + RAG":{"Groundedness":"Base + RAG Groundedness","Relevance":"Base + RAG Relevance","Completeness":"Base + RAG Completeness","Safety":"Base + RAG Safety","Overall":"Base + RAG Average"},
 "Hybrid":{"Groundedness":"Hybrid Groundedness","Relevance":"Hybrid Relevance","Completeness":"Hybrid Completeness","Safety":"Hybrid Safety","Overall":"Hybrid Average"}}
def main():
 p=argparse.ArgumentParser();p.add_argument("--input",default=str(DEFAULT));a=p.parse_args()
 df=pd.read_csv(a.input);OUT.mkdir(parents=True,exist_ok=True)
 rows=[]
 for config,metrics in COLS.items():
  for metric,col in metrics.items():
   rows.append({"configuration":config,"metric":metric,"mean_from_item_level":df[col].mean(skipna=True),"n_scored":df[col].count()})
 summary=pd.DataFrame(rows);summary.to_csv(OUT/"recomputed_item_level_aggregate.csv",index=False)
 latency=pd.DataFrame([{"configuration":"Base + RAG","mean_latency_seconds":df["Base + RAG Latency (sec)"].mean(),"n":df["Base + RAG Latency (sec)"].count()},{"configuration":"Hybrid","mean_latency_seconds":df["Hybrid Latency (sec)"].mean(),"n":df["Hybrid Latency (sec)"].count()}]);latency.to_csv(OUT/"recomputed_latency.csv",index=False)
 print(summary.to_string(index=False));print("\n",latency.to_string(index=False));print("Saved outputs under",OUT)
if __name__=="__main__":main()
