import streamlit as st
from scripts.answer import run_query

st.set_page_config(page_title="Reactome Graph-RAG Demo", layout="wide")
st.title("Reactome Graph-aware RAG Demo")
st.write("Small proof-of-concept for grounded pathway Q&A over a tiny Reactome subset.")

question = st.text_input(
    "Ask a question",
    placeholder="What happens after EGFR activation?"
)

example_qs = [
    "Summarize the apoptosis pathway.",
    "What happens after EGFR activation?",
    "What role does TP53 play in apoptosis?",
]

st.caption("Examples:")
for q in example_qs:
    st.code(q)

if st.button("Run") and question:
    with st.spinner("Retrieving and reasoning..."):
        answer, contexts = run_query(question)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Retrieved Evidence")
    for c in contexts:
        with st.expander(f"{c['title']} ({c['node_type']})"):
            st.write(c["text"])
            st.markdown(f"[Open Reactome source]({c['source_url']})")