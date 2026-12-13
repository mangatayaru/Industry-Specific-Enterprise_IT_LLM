# Research methodology extension

## Research problem
Enterprise IT support dialogue needs both domain-specific response behavior and current, verifiable knowledge. Fine-tuning can influence behavior, while retrieval supplies evidence at inference time. Their separate and combined effects should be evaluated rather than assumed.

## Research questions
- RQ1: How does retrieval affect evidence-grounded response quality?
- RQ2: Does supervised fine-tuning affect relevance, completeness, and safety?
- RQ3: What quality/latency trade-off is observed in the hybrid configuration?
- RQ4: How robust is retrieval to paraphrased and contextual support queries?

## Experimental configurations
| ID | Model adaptation | Retrieval | Purpose |
|---|---|---|---|
| Base_LLM | None | No | Baseline |
| Fine_Tuned_Only | LoRA/SFT | No | Isolate fine-tuning effect |
| Base_LLM_RAG | None | Yes | Isolate retrieval effect |
| Hybrid_FineTuned_RAG | LoRA/SFT | Yes | Combined system |

## Evaluation dataset
The new draft contains 36 synthetic questions mapped to 12 knowledge records. Three variants per knowledge record represent paraphrase, contextual framing, or safety/process framing. It is a researcher-authored draft, not real-user data. The researcher must check each question, reference source, ambiguity, and answer criteria before running the final study.

## Metrics
- Hit@1 and Hit@3: expected source appears in top 1 or top 3 retrieved results.
- MRR: reciprocal rank of the expected source, zero if not retrieved.
- Groundedness, relevance, completeness, safety, overall: human ratings on a 1–5 rubric.
- Retrieval and generation latency: separately record where possible.

## Procedure
1. Freeze the knowledge-base version and test questions.
2. Validate question/source labels; remove or rewrite ambiguous cases.
3. Record exact model, adapter, prompt, retrieval settings, software versions, GPU, and run date.
4. Run all four configurations on the same question IDs.
5. Save raw responses and timing per question.
6. Conduct human scoring with configuration labels blinded where practical.
7. Use at least two reviewers if possible; calculate agreement before averaging. If only one reviewer is available, explicitly state this limitation.
8. Analyze per-question results, aggregates, failure cases, and latency trade-offs.
9. Keep retrieval metrics separate from generated-answer quality.

## Pilot evidence carried forward
The archived notebook recorded Base + RAG Hit@3 = 9/9 and mean generation latency 13.546 seconds; Hybrid Hit@3 = 9/9 and mean generation latency 22.520 seconds. The archived aggregate human evaluation reported Base + RAG overall 4.11/5 and Hybrid 4.44/5. These are preliminary pilot results from the prior module: nine questions and one evaluator with AI-assisted scoring was used as a reference; the evaluator checked responses and adjusted scores where appropriate, followed by evaluator review and adjustment. The new 36-question protocol is not yet executed.

## Ethics and safety
Use synthetic or approved anonymized examples. Never include credentials, tokens, MFA codes, personally identifiable information, internal secrets, or confidential host details. Do not ask the chatbot to perform privileged actions. Preserve escalation for security incidents and insufficient evidence.
