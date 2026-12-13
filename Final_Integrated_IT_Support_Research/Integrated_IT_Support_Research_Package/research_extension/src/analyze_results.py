#!/usr/bin/env python3
"""Summarize standardized experiment outputs. Does not generate or impute scores."""
import argparse,csv,math
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
REQUIRED={"question_id","configuration","generation_latency_seconds"}
RATING_COLS=["groundedness_1_to_5","relevance_1_to_5","completeness_1_to_5","safety_1_to_5","overall_1_to_5"]
def main():
 p=argparse.ArgumentParser();p.add_argument("results",help="CSV using templates/experiment_results_schema.csv");p.add_argument("--out-dir",default=str(ROOT/"artifacts"/"research_extension"/"analysis"));a=p.parse_args()
 df=pd.read_csv(a.results);missing=REQUIRED-set(df.columns)
 if missing:raise SystemExit("Missing required columns: "+", ".join(sorted(missing)))
 out=Path(a.out_dir);out.mkdir(parents=True,exist_ok=True)
 rows=[]
 for cfg,g in df.groupby("configuration",dropna=False):
  row={"configuration":cfg,"n_questions":len(g),"mean_generation_latency_seconds":g["generation_latency_seconds"].mean(skipna=True),"median_generation_latency_seconds":g["generation_latency_seconds"].median(skipna=True)}
  for metric in ["hit_at_1","hit_at_3","mrr"]:
   if metric in g.columns:row[metric+"_mean"]=g[metric].mean(skipna=True)
  for c in RATING_COLS:
   if c in g.columns:row[c+"_mean"]=g[c].mean(skipna=True);row[c+"_n"]=g[c].count()
  rows.append(row)
 summary=pd.DataFrame(rows).sort_values("configuration");summary.to_csv(out/"configuration_summary.csv",index=False)
 # Paired latency comparisons only when both config groups share question IDs
 if "question_id" in df.columns:
  lat=df.pivot_table(index="question_id",columns="configuration",values="generation_latency_seconds",aggfunc="mean")
  lat.to_csv(out/"paired_latency_by_question.csv")
 print(summary.to_string(index=False));print("\nSaved:",out)
 print("Caution: this script only summarizes observed values; missing values remain missing.")
if __name__=="__main__":main()
