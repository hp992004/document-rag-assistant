import streamlit as st

from utils.loader import load_document
from utils.embeddings import create_vector_store
from utils.rag_chain import get_llm

st.title("📄 Document RAG Assistant")

uploaded_file = st.file_uploader(
    "Upload PDF/DOCX/TXT",
    type=["pdf", "txt", "docx"]
)

if uploaded_file:

    docs = load_document(uploaded_file)

    vector_db = create_vector_store(docs)

    st.session_state.vector_db = vector_db

    st.success("Document processed successfully!")

question = st.text_input(
    "Ask a question about the document"
)

if question:

    retriever = st.session_state.vector_db.as_retriever()

    retrieved_docs = retriever.invoke(question)

    context = "\n\n".join(
        [doc.page_content for doc in retrieved_docs]
    )

    llm = get_llm()

    prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{question}
"""

    answer = llm.invoke(prompt)

    st.write("### Answer")

    st.write(answer.content)