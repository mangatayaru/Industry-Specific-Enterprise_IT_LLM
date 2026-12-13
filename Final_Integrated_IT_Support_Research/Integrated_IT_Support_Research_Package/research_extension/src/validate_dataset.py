#!/usr/bin/env python3
"""Validate draft evaluation-question CSV structure and expected source IDs."""
import argparse, csv, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DEFAULT=ROOT/"research_extension"/"data"/"expanded_evaluation_questions_draft.csv"
KNOWLEDGE=ROOT/"data"/"raw"/"it_support_knowledge.jsonl"
REQUIRED={"question_id","question","expected_source","category","dataset_origin","review_status"}
def main():
 p=argparse.ArgumentParser();p.add_argument("--questions",default=str(DEFAULT));a=p.parse_args()
 known={json.loads(x)["id"] for x in KNOWLEDGE.read_text(encoding="utf-8").splitlines() if x.strip()}
 rows=list(csv.DictReader(open(a.questions,encoding="utf-8-sig")))
 errs=[];seen=set()
 for i,r in enumerate(rows,2):
  miss=REQUIRED-set(r)
  if miss:errs.append(f"row {i}: missing columns {sorted(miss)}");continue
  if not r["question_id"] or r["question_id"] in seen:errs.append(f"row {i}: empty or duplicate question_id {r['question_id']!r}")
  seen.add(r["question_id"])
  if not r["question"].strip():errs.append(f"row {i}: empty question")
  if r["expected_source"] not in known:errs.append(f"row {i}: unknown expected_source {r['expected_source']}")
  if r["dataset_origin"]!="synthetic_draft":errs.append(f"row {i}: dataset_origin must remain synthetic_draft unless provenance changes")
 if len(rows)!=36:errs.append(f"expected 36 draft rows, found {len(rows)}")
 if errs:
  print("VALIDATION FAILED");print("\\n".join(errs));raise SystemExit(1)
 print(f"Validation passed: {len(rows)} unique draft questions mapped to {len(known)} known knowledge records.")
 print("Label/content review is still required; structural validation is not semantic validation.")
if __name__=="__main__":main()
