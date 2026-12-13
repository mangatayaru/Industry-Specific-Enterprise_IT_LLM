import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"research_extension"/"src"/"run_generation_experiment.py"
spec=importlib.util.spec_from_file_location("research_runner",SCRIPT)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
def test_four_configuration_ablation_matrix():
 assert set(module.CONFIGS)=={"Base_LLM","Fine_Tuned_Only","Base_LLM_RAG","Hybrid_FineTuned_RAG"}
 assert module.CONFIGS["Base_LLM"]=={"use_adapter":False,"use_retrieval":False}
 assert module.CONFIGS["Fine_Tuned_Only"]=={"use_adapter":True,"use_retrieval":False}
 assert module.CONFIGS["Base_LLM_RAG"]=={"use_adapter":False,"use_retrieval":True}
 assert module.CONFIGS["Hybrid_FineTuned_RAG"]=={"use_adapter":True,"use_retrieval":True}
