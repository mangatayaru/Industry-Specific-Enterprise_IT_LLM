# Research paper working outline (write final prose in your own words)

**Suggested title:** Evaluating Retrieval-Augmented Generation and Fine-Tuning Strategies for Enterprise IT Support Conversational AI

## Abstract
Summarize the problem, 4 configurations, dataset/evaluation design, actual results after experiments, and cautious conclusion. Do not fill result claims before the new experiment runs.

## I. Introduction
- Enterprise IT support context and repetitive knowledge-based requests.
- Problem: answer quality, grounding, consistency, latency, and safe escalation.
- Research question and objectives.
- Explain this study is an extension of the previous NLP chatbot implementation.

## II. Industry Analysis
- Enterprise service desk/support model and knowledge management.
- Trends: self-service, conversational interfaces, LLM assistants, governance.
- Requirements: correctness, source traceability, privacy, security, escalation.
- Use verified sources for regulatory/security context.

## III. Literature Review
- Conversational AI and support automation.
- Retrieval-Augmented Generation.
- Parameter-efficient fine-tuning/LoRA/QLoRA.
- Evaluation of groundedness, retrieval, answer quality, safety, latency.
- Synthesize research gap; avoid claims of novelty without literature evidence.

## IV. Methodology
- Previous-module system and what was reused.
- Data sources, synthetic dataset disclosure, preprocessing.
- Model, adapter, embedding, FAISS, prompt, and runtime settings.
- Four configurations and controlled protocol.
- Metrics and human-evaluation rubric.

## V. Experiments and Results
- Dataset profile and label validation.
- Hit@1, Hit@3, MRR.
- Groundedness, relevance, completeness, safety and overall human ratings.
- Latency distributions and paired per-question comparisons.
- Qualitative cases: success, retrieval miss, unsupported question, unsafe request.

## VI. Discussion
- Explain actual findings, not just restate tables.
- Discuss quality/latency trade-off and retrieval-vs-generation distinction.
- Industry implications, deployment controls, maintenance, human escalation.

## VII. Limitations and Ethical Considerations
- Small curated knowledge base.
- Synthetic draft queries; limited coverage.
- Small pilot; single AI-assisted evaluator for old aggregate scores.
- Model/runtime variability.
- No real enterprise deployment or action execution.

## VIII. Conclusion and Future Work
- Summarize actual observed results and contribution.
- Future: larger approved dataset, more reviewers, inter-rater reliability, additional models, adversarial tests, retrieval reranking, production governance.

## Appendix
- Code/configs, prompts, dataset schema, evaluation rubric, result logs, reproducibility steps.
