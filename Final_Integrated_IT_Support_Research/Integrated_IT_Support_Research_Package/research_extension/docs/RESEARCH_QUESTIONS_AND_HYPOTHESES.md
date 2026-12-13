# Research Questions and Hypotheses

## Chosen industry
Technology and Information Technology (IT), with the focused use case of enterprise IT support / troubleshooting dialogue. This choice is consistent with the assignment's allowed industry list and example of tech support.

## Research question
On a fixed set of enterprise IT-support questions, how do supervised domain adaptation (QLoRA) and retrieval-augmented generation (RAG), separately and together, affect answer groundedness, relevance, completeness, safety, and response latency?

## Primary hypothesis (H1)
The Hybrid Fine-Tuned + RAG configuration will achieve a higher mean human-rated groundedness score than the Base LLM configuration on the same held-out IT-support questions.

## Null hypothesis (H0)
The Hybrid Fine-Tuned + RAG configuration will not achieve a higher mean human-rated groundedness score than the Base LLM configuration on the same held-out IT-support questions.

## Secondary hypotheses
- H1a: Hybrid Fine-Tuned + RAG will have higher mean completeness than Base LLM.
- H1b: Base LLM + RAG will have higher mean groundedness than Base LLM without retrieval.
- H1c: RAG configurations will improve evidence retrieval measures (Hit@k / MRR) versus no-retrieval configurations where retrieval is applicable.
- H1d: Fine-tuned configurations may incur higher latency; latency is a trade-off outcome, not presumed to improve.

## Experimental conditions
1. Base_LLM — base Qwen2.5-1.5B-Instruct, no retrieval, no adapter.
2. Fine_Tuned_Only — base model plus trained QLoRA adapter, no retrieval.
3. Base_LLM_RAG — base model with retrieved knowledge context.
4. Hybrid_FineTuned_RAG — base model plus adapter and retrieved knowledge context.

## Outcomes and analysis
Primary outcome: per-question human groundedness rating on a 1–5 rubric. Secondary outcomes: relevance, completeness, safety, overall rating, retrieval Hit@1/Hit@3/MRR (for retrieval conditions), and latency. Use identical held-out questions and comparable generation settings across conditions. Analyze paired question-level ratings; report sample size, mean, standard deviation, confidence intervals and an appropriate paired test only when item-level scores and sufficient sample exist. If only one reviewer or a very small sample is available, label results exploratory.

## Status / integrity note
Hypotheses are proposed, not confirmed. The 36-question extension dataset is synthetic draft material mapped to starter KB entries and requires human review. The pilot's 9-question results are preliminary evidence only. Run the complete four-condition experiment and complete item-level evaluation before writing findings as results. Do not fabricate scores or imply a hypothesis was accepted.
