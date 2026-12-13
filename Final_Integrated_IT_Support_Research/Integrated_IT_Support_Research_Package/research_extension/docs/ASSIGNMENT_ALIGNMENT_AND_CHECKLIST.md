# Assignment Alignment and Submission Checklist

This project follows the provided assignment brief at a high level: an industry-specific conversational AI research paper extending the Deep Learning for NLP module project.

## Brief mapping
- Industry choice: Technology and Information Technology (IT); focused application: enterprise IT support.
- Bot: Streamlit conversational demo using a pretrained Hugging Face instruction model, domain adaptation via QLoRA, and knowledge retrieval.
- Data: starter IT-support SFT pairs and knowledge articles are included. They are educational/synthetic starter examples; not enterprise customer interaction logs.
- Training: intended for Google Colab with a compatible GPU (T4 when available). Training is capped/configured in code; verify configured epoch value and record actual run.
- Evaluation: four-condition comparison protocol, retrieval metrics and human ratings. Evaluation must be run; code scaffolds and preliminary archived metrics are not newly verified results.
- Documentation: methodology, architecture, demo/video script, presentation outline, interview prep and rubric checklist are included.
- Research-paper sections: working draft and outline exist; use the institution's mandatory template and required writing structure.
- Presentation/reporting: presentation outline and video script included.

## Before submission
- [ ] Read the assignment's linked official template and sample; the supplied brief states a mandatory template and two-paragraph writing structure. The template file itself is not included in this ZIP.
- [ ] Confirm author name, institutional affiliation, submission date and citation style.
- [ ] Review dataset sources/licensing and replace/augment synthetic draft data with approved, verified domain material if required.
- [ ] Review the 36 draft test questions and expected-source mappings for correctness and leakage.
- [ ] Run prepare_data, build_index, train_qlora, base project evaluation, retrieval extension evaluation and all four generation configurations in Colab.
- [ ] Save run metadata (model/revision, dataset versions, prompt, decoding settings, package versions, GPU, seeds, training configuration).
- [ ] Complete human evaluation at item level; preferably two independent reviewers with anonymized/blinded outputs.
- [ ] Run analysis and include actual outputs, limitations and latency tradeoffs.
- [ ] Reconcile paper claims with observed metrics. Do not report pilot or synthetic example figures as final experimental outcomes.
- [ ] Record a demonstration video and prepare slides using included outline.
