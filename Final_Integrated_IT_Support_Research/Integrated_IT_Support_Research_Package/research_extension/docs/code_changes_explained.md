# Code changes explained

This extension preserves the original chatbot workflow, training script, datasets, and corrected Colab notebook. It adds research code and makes a targeted change to the RAG engine plus a small app initialization change so four ablation configurations can be run consistently.

## Core engine changes: `src/rag_engine.py`
The original wrapper was retrieval-only. It now accepts three controls: `use_adapter`, `use_retrieval`, and `require_adapter`. Retrieval components are loaded only when retrieval is enabled. The response path can generate a cautious general answer without retrieved context, or use retrieved evidence and fallback when retrieval is weak. It now records retrieved IDs and separate retrieval/generation/end-to-end latency fields. This makes the four research ablation configurations possible while preserving the existing app default behavior.

## Streamlit change: `app.py`
The app explicitly requests the adapter and retrieval and now requires the trained adapter to exist. This prevents a demo labeled as fine-tuned from silently running the base model when the adapter is missing.

## `research_extension/src/run_generation_experiment.py`
Runs one of four configurations per command: Base LLM, Fine-Tuned Only, Base LLM + RAG, or Hybrid Fine-Tuned + RAG. It saves per-question answers, source IDs, retrieval metrics (when retrieval is enabled), latency fields, and blank human-rating fields. The script requires GPU/model assets and has not been run as part of this package build.

## `research_extension/src/validate_dataset.py`
Checks the expanded draft evaluation CSV for required columns, 36 rows, unique question IDs, non-empty questions, and expected-source IDs that exist in the original knowledge base. It also verifies that the provenance marker remains `synthetic_draft`. It cannot judge semantic correctness; a researcher must review the wording and source labels.

## `research_extension/src/evaluate_retrieval.py`
Runs the embedding model over the draft questions and searches the already-built FAISS index. It does not load the LLM, generate answers, or require the adapter. It logs retrieved source IDs, Hit@1, Hit@3, MRR, and retrieval latency per question. The output includes synthetic-draft provenance and review status.

### Metric definitions
- **Hit@1:** expected source is the first retrieved record.
- **Hit@3:** expected source is among the first three.
- **MRR:** reciprocal of the rank of the expected source; zero when absent.
- **Retrieval latency:** elapsed time for query embedding plus FAISS search in this script; not end-to-end generation latency.

## `research_extension/src/analyze_results.py`
Reads a standardized experiment-results CSV and groups observed results by configuration. It calculates mean/median generation latency, means for retrieval metrics when columns are present, and means/counts for human ratings. It exports a configuration summary and paired latency table. It does not fill missing scores, simulate responses, or create results.

## `research_extension/src/reconcile_pilot_manual_eval.py`
Recalculates descriptive pilot averages from the supplied nine-question scoring CSV and exports separate aggregate score and latency tables. This was added because the earlier package's aggregate table had discrepancies with the item-level scores.

## Dataset and templates
- `expanded_evaluation_questions_draft.csv/jsonl`: 36 researcher-authored draft synthetic prompts, three per existing knowledge record.
- `human_evaluation_matrix_144_rows.csv`: each prompt paired with all four configurations, ready for human ratings; all rating cells are intentionally blank.
- `experiment_results_schema.csv`: output schema for experiment records.

## New experiment is not automatically executed
The four-configuration generation experiment needs model/adapter runs in Colab or another compatible GPU environment. This package contains protocol and analysis infrastructure, not fabricated new generation results.
