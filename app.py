import streamlit as st
from src.rag_engine import ITSupportRAG

st.set_page_config(page_title="Enterprise IT Support Assistant", page_icon="🛠️", layout="centered")
st.title("🛠️ Enterprise IT Support Assistant")
st.caption("Research prototype | QLoRA fine-tuning + retrieval | Not connected to production systems")

@st.cache_resource(show_spinner=False)
def load_bot():
    return ITSupportRAG(use_adapter=True, use_retrieval=True, require_adapter=True)

with st.sidebar:
    st.header("Prototype limitations")
    st.write("Uses a bundled educational knowledge base. It cannot execute fixes, access company systems, or verify incidents.")
    st.warning("Never enter passwords, tokens, MFA codes, personal data, or confidential incident details.")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Retrieved knowledge sources"):
                for source in msg["sources"]:
                    st.write(f"- **{source['id']} — {source['title']}** (similarity: {source['score']})")

query = st.chat_input("Describe your IT issue (exclude secrets)...")
if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Retrieving knowledge and generating a response..."):
                result = load_bot().answer(query)
            st.markdown(result["answer"])
            if result.get("sources"):
                with st.expander("Retrieved knowledge sources"):
                    for source in result["sources"]:
                        st.write(f"- **{source['id']} — {source['title']}** (similarity: {source['score']})")
            st.caption("Similarity scores are retrieval signals, not calibrated confidence or proof of correctness.")
            st.session_state.messages.append({"role": "assistant", "content": result["answer"], "sources": result.get("sources", [])})
        except Exception as exc:
            msg = str(exc)
            if "CUDA" in msg or "GPU" in msg:
                st.error("The model requires a CUDA-capable GPU in this project configuration. In Colab, select Runtime → Change runtime type → T4 GPU, then rerun setup/training/index cells.")
            elif "vector_index" in msg or "knowledge.faiss" in msg:
                st.error("The retrieval index is missing. Run the data preparation and index-building steps in the Colab notebook first.")
            elif "final_adapter" in msg or "adapter" in msg.lower():
                st.error("The fine-tuned adapter may be missing. Complete the QLoRA training cell, or update the model-loading configuration for a base-only demo.")
            else:
                st.error("Could not initialize or run the chatbot. Check the notebook setup, model access, and logs.")
            st.exception(exc)
