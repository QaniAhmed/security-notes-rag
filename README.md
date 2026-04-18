# 🔐 Security Notes RAG System (LangChain + Chroma + OpenAI)

This project is a simple **Retrieval-Augmented Generation (RAG)** system built using LangChain, OpenAI embeddings, and Chroma vector database.  
It allows you to ask questions about cybersecurity notes and get AI-generated answers based only on the provided PDF context.

---

# 🚀 Features

- Load PDF documents using LangChain
- Split content using Markdown headers (structure-aware chunking)
- Generate embeddings using OpenAI
- Store embeddings in Chroma vector database
- Perform semantic search (Retriever)
- Use LLM (GPT-4o) to answer questions based on retrieved context

---

# 🧠 Tech Stack

- Python
- LangChain
- OpenAI API
- Chroma DB
- PyPDFLoader

---

# 📂 Project Workflow

### 1. Load PDF
The system loads a PDF file (`notes.pdf`) and extracts its pages.

### 2. Split Documents
Uses `MarkdownHeaderTextSplitter` to split content based on:
- `# Title`
- `## Attack Type`

This keeps structure and meaning of security topics.

### 3. Embeddings
Converts text into vector embeddings using OpenAI:

- Model: `text-embedding-ada-002`

### 4. Vector Storage
Stores embeddings in Chroma DB for fast similarity search.

### 5. Retriever
Uses MMR (Maximal Marginal Relevance) to retrieve relevant chunks:

- `k=3`

### 6. RAG Chain
Combines:
- Retriever
- Prompt Template
- GPT-4o model
- Output Parser

---

# ⚙️ Installation

```bash
pip install langchain langchain-community langchain-openai langchain-chroma chromadb pypdf
