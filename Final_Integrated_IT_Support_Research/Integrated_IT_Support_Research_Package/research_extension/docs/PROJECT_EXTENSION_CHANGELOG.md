# Research extension change log

## What remains from the previous NLP module
- Original enterprise IT support chatbot and Streamlit UI.
- Existing knowledge and supervised fine-tuning starter datasets.
- Existing QLoRA training, FAISS index building, retrieval/generation, and Colab notebook.
- Original 9-question pilot evaluation, supplied aggregate human ratings, and audit notes.

## New work added for the research extension
1. A formal research protocol with research questions and testable hypotheses.
2. A four-configuration experiment matrix: Base LLM, Fine-Tuned Only, Base LLM + RAG, Hybrid Fine-Tuned + RAG.
3. A draft 36-question evaluation set (3 paraphrases/context/safety variants per 12 knowledge records). These are synthetic researcher-authored questions—not real incident logs—and require manual review before final evaluation.
4. A 144-row human evaluation worksheet (36 questions × 4 configurations) with blank scoring cells.
5. A standardized experiment-result CSV schema.
6. Retrieval-only evaluation code that calculates Hit@1, Hit@3, MRR, and retrieval latency without loading the generation model.
7. Result-analysis code for per-configuration latency, retrieval metrics, and manual ratings. It does not impute, fabricate, or fill missing scores.
8. Research paper outline, methods protocol, limitations/ethics, presentation/video outline, and interview Q&A prep.
9. Core model wrapper ablation support: retrieval can be disabled, adapter loading is explicit, and separate retrieval/generation/end-to-end timings are returned.
10. Streamlit initialization now requires the fine-tuned adapter to be present for the fine-tuned demo, avoiding silent base-model fallback.

## What is intentionally not claimed
- No new generation-model experiment is claimed as completed in this package.
- The expanded 36-question draft dataset has not been manually validated.
- The 4-configuration experiment is a protocol; only Base + RAG and Hybrid pilot evidence was present in the archived project.
- Original human evaluation was nine questions, one evaluator, and AI-assisted reference scoring with evaluator review; aggregate scores are preliminary. The item-level scores are blank because they were not supplied.
- Original pilot retrieval Hit@3 9/9 is retrieval success, not 100% generated-answer accuracy.
