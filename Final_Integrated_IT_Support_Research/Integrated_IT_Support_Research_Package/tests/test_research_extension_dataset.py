import csv, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CSV=ROOT/"research_extension"/"data"/"expanded_evaluation_questions_draft.csv"
KB=ROOT/"data"/"raw"/"it_support_knowledge.jsonl"
def test_research_extension_draft_dataset_structure():
 rows=list(csv.DictReader(open(CSV,encoding="utf-8-sig")))
 known={json.loads(x)["id"] for x in KB.read_text(encoding="utf-8").splitlines() if x.strip()}
 assert len(rows)==36
 assert len({r["question_id"] for r in rows})==36
 assert all(r["question"].strip() for r in rows)
 assert all(r["expected_source"] in known for r in rows)
 assert all(r["dataset_origin"]=="synthetic_draft" for r in rows)
def test_human_evaluation_matrix_has_144_blank_rating_rows():
 path=ROOT/"research_extension"/"templates"/"human_evaluation_matrix_144_rows.csv"
 rows=list(csv.DictReader(open(path,encoding="utf-8-sig")))
 assert len(rows)==144
 assert all(not r["overall_1_to_5"] for r in rows)
 assert {r["configuration"] for r in rows}=={"Base_LLM","Fine_Tuned_Only","Base_LLM_RAG","Hybrid_FineTuned_RAG"}
