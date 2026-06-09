# Document-Based RAG Application

A Retrieval-Augmented Generation (RAG) application built using:

- Streamlit
- LangChain
- FAISS
- HuggingFace Embeddings
- Ollama (Llama 3)

## Features

- Upload PDF, DOCX, and TXT files
- Ask questions about uploaded documents
- Semantic search using embeddings
- Local LLM support via Ollama
- Retrieval-Augmented Generation (RAG)

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Project Structure

```text
document-based-rag/
│
├── app.py
├── requirements.txt
├── README.md
│
└── utils/
    ├── loader.py
    ├── embeddings.py
    └── rag_chain.py
```

## Future Improvements

- Multi-file support
- Chat history
- Source citations
- OCR for scanned PDFs
- Persistent vector database