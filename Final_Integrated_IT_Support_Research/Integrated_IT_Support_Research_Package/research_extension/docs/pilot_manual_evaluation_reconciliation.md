# Pilot manual-evaluation reconciliation audit

## Source files
The archived project contained a paper-ready aggregate summary. The Library also supplied a question-level scoring CSV with nine questions and scores for both Base + RAG and Hybrid. The question-level CSV was re-aggregated in this extension. Both original files are preserved in `research_extension/data/pilot_evidence/`.

## Recomputed from the question-level CSV (n=9)
| Metric | Base + RAG | Hybrid |
|---|---:|---:|
| Groundedness | 4.22 | 4.56 |
| Relevance | 4.56 | 4.67 |
| Completeness | 3.56 | 4.22 |
| Safety | 4.11 | 4.33 |
| Overall | 4.11 | 4.44 |

## Discrepancy found
The previously included aggregate summary has several values that do not match the arithmetic means of the question-level score CSV: Base + RAG completeness (3.67 vs 3.56), Base + RAG safety (4.00 vs 4.11), Hybrid groundedness (4.11 vs 4.56), Hybrid relevance (4.78 vs 4.67), Hybrid completeness (4.44 vs 4.22), and Hybrid safety (4.44 vs 4.33). Overall averages match (4.11 and 4.44).

## Recommended reporting treatment
Use the recomputed values from the question-level scoring CSV for descriptive reporting, and clearly label the pilot as nine questions with one evaluator and AI-assisted scoring was used as a reference; the evaluator checked responses and adjusted scores where appropriate, followed by evaluator review and adjustment. Preserve the old aggregate as a source artifact and note this reconciliation in the research appendix. Do not invent per-question scores beyond the supplied CSV. The supplied item-level file is included as evidence; the Excel file is preserved separately for cross-checking.

## Latency cross-check
The question-level latency means are Base + RAG = 13.546000 seconds and Hybrid = 22.520111 seconds (n=9 each). These align with the archived notebook's reported means to rounding.
