import os, json, time
from pathlib import Path
import faiss
import numpy as np
import torch
from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import PeftModel

ROOT=Path(__file__).resolve().parents[1]
INDEX_DIR=ROOT/"artifacts"/"vector_index"
ADAPTER=ROOT/"artifacts"/"it-support-qlora"/"final_adapter"
BASE=os.getenv("MODEL_ID","Qwen/Qwen2.5-1.5B-Instruct")
MIN_SCORE=float(os.getenv("MIN_RETRIEVAL_SCORE","0.25"))

class ITSupportRAG:
    """Model wrapper supporting research ablations with retrieval/adapters on or off."""
    def __init__(self, use_adapter=True, use_retrieval=True, require_adapter=False):
        if not torch.cuda.is_available():
            raise RuntimeError("This model configuration expects CUDA. Use Colab T4 GPU or adapt loading for CPU.")
        self.use_adapter=bool(use_adapter)
        self.use_retrieval=bool(use_retrieval)
        self.embedder=None; self.index=None; self.chunks=[]
        if self.use_retrieval:
            self.embedder=SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
            self.index=faiss.read_index(str(INDEX_DIR/"knowledge.faiss"))
            self.chunks=json.loads((INDEX_DIR/"chunks.json").read_text(encoding="utf-8"))
        if self.use_adapter and require_adapter and not ADAPTER.exists():
            raise FileNotFoundError(f"Fine-tuned adapter is required for this experiment but was not found: {ADAPTER}")
        self.tokenizer=AutoTokenizer.from_pretrained(BASE,trust_remote_code=True)
        q=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type="nf4",bnb_4bit_compute_dtype=torch.float16)
        base=AutoModelForCausalLM.from_pretrained(BASE,quantization_config=q,device_map="auto",trust_remote_code=True)
        if self.use_adapter and ADAPTER.exists():
            self.model=PeftModel.from_pretrained(base,str(ADAPTER))
        else:
            self.model=base
        self.model.eval()

    def retrieve(self, query, k=3):
        if not self.use_retrieval:
            raise RuntimeError("Retrieval is disabled for this experiment configuration.")
        vec=self.embedder.encode([query],normalize_embeddings=True,convert_to_numpy=True).astype("float32")
        scores,idx=self.index.search(vec,k)
        out=[]
        for score,i in zip(scores[0],idx[0]):
            if i>=0:
                item=dict(self.chunks[int(i)])
                item["score"]=float(score); out.append(item)
        return out

    def answer(self, query, history=None):
        docs=[];retrieval_latency=0.0;retrieval_scores=[]
        if self.use_retrieval:
            t0=time.perf_counter();docs=self.retrieve(query);retrieval_latency=time.perf_counter()-t0
            retrieval_scores=[d["score"] for d in docs]
            retrieved_ids=[d["id"] for d in docs]
            if not docs or docs[0]["score"]<MIN_SCORE:
                return {"answer":"I could not find sufficiently relevant, verified guidance in the current IT support knowledge base. Please share only non-sensitive diagnostic details or contact the authorized IT support team.","sources":[],"retrieved_ids":retrieved_ids,"retrieval_scores":retrieval_scores,"retrieval_latency_seconds":retrieval_latency,"generation_latency_seconds":0.0,"end_to_end_latency_seconds":retrieval_latency,"fallback":True}
            evidence="\n\n".join(f"[{d['id']}] {d['text']}" for d in docs)
            system="You are an enterprise IT support assistant. Answer only from the supplied evidence. If evidence is insufficient, say so and recommend escalation. Never request passwords, tokens, MFA codes, or recommend disabling security controls. Provide concise numbered steps. Cite evidence IDs like [VPN-001]."
            user=f"Question: {query}\n\nVerified knowledge snippets:\n{evidence}\n\nAnswer using only relevant evidence and cite the IDs."
        else:
            retrieved_ids=[]
            system="You are an enterprise IT support assistant. Give cautious, general troubleshooting guidance. Do not claim to know organization-specific procedures or verified system state. If the question requires company-specific knowledge or evidence you do not have, state that clearly and recommend authorized IT support. Never request passwords, tokens, MFA codes, or recommend disabling security controls."
            user=f"Question: {query}\n\nProvide safe general guidance, clearly state uncertainty, and recommend escalation where company-specific verification is needed."
        messages=[{"role":"system","content":system},{"role":"user","content":user}]
        prompt=self.tokenizer.apply_chat_template(messages,tokenize=False,add_generation_prompt=True)
        inputs=self.tokenizer(prompt,return_tensors="pt").to(self.model.device)
        t0=time.perf_counter()
        with torch.no_grad():
            out=self.model.generate(**inputs,max_new_tokens=280,do_sample=False,repetition_penalty=1.08,eos_token_id=self.tokenizer.eos_token_id)
        generation_latency=time.perf_counter()-t0
        generated=out[0][inputs["input_ids"].shape[1]:]
        answer=self.tokenizer.decode(generated,skip_special_tokens=True).strip()
        sources=[{"id":d["id"],"title":d["title"],"score":round(d["score"],3)} for d in docs]
        return {"answer":answer,"sources":sources,"retrieved_ids":retrieved_ids,"retrieval_scores":retrieval_scores,"retrieval_latency_seconds":retrieval_latency,"generation_latency_seconds":generation_latency,"end_to_end_latency_seconds":retrieval_latency+generation_latency,"fallback":False}
