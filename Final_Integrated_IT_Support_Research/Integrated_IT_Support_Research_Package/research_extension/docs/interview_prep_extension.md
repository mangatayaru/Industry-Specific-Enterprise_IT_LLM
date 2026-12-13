# Research extension interview preparation

## What is the research contribution?
A controlled comparison of fine-tuning and retrieval strategies for an enterprise IT-support conversational AI, with retrieval metrics, response-quality ratings, safety review, and latency analysis. This is an applied comparative contribution; do not claim a new architecture.

## How is it different from the previous NLP project?
The previous module implemented the chatbot. The research extension formalizes research questions, expands and validates the test set, runs controlled comparisons, evaluates quality/grounding/safety/latency, analyzes failures, and interprets results academically.

## Why four configurations?
They isolate the effects of model adaptation and retrieval: baseline, fine-tuning only, retrieval only, and their combination.

## What does Hit@3 mean?
The expected knowledge record appears among the top three retrieved records. It is not a measure of generated answer accuracy.

## Why can Hybrid be slower?
The adapter-based model may have additional loading/compute overhead and response-generation behavior; measure actual runtime and avoid attributing the cause without profiling.

## What are limitations?
Small educational knowledge base, synthetic evaluation questions, small pilot test, prior manual evaluation with one evaluator and AI assistance, no real deployment, and model/runtime variability.

## How to strengthen it?
Larger approved dataset, validated labels, independent evaluators, inter-rater agreement, more models, controlled repetitions, confidence intervals where appropriate, and real enterprise deployment evaluation under governance.
