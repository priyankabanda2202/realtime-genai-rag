📘 Real-Time GenAI RAG System (FastAPI + Docker + Ollama)

A production-style Retrieval Augmented Generation (RAG) service that:

• ingests documents in real time
• builds vector embeddings
• enables low-latency semantic Q&A
• runs fully containerized
• supports metrics monitoring

🏗 Architecture
Client → FastAPI → Vector DB → LLM → Response
                ↘ Metrics

🚀 Features

Real-time document ingestion

Chunking + embeddings

Semantic retrieval

LLM answer generation

Dockerized deployment

API authentication

Performance metrics

🛠 Tech Stack

FastAPI

LangChain

ChromaDB

Ollama (local LLM)

Docker

Prometheus metrics

▶ Run Locally
docker build -t realtime-genai .
docker run -p 8000:8000 realtime-genai


Visit:

http://localhost:8000/docs

📊 Example

Upload document → Ask natural language questions → Get sourced answers.

🌍 Cloud Ready

Deployed successfully on AWS EC2.
# 🚀 Real-Time GenAI RAG System (Production Style)

Enterprise-style Generative AI system built with:

- FastAPI (API layer)
- Ollama (local LLM inference)
- ChromaDB (vector store)
- LangChain (RAG pipeline)
- Docker (containerized)
- Prometheus metrics
- AWS EC2 deployment

## Features

✅ Upload documents  
✅ Semantic search + GenAI answers  
✅ Source-backed responses  
✅ Cloud ready  
✅ Observability metrics  

---

## Run Locally

```bash
docker build -t realtime-genai .
docker run -p 8000:8000 realtime-genai
# 🚀 Real-Time GenAI RAG System (Production Style)

Enterprise-style Generative AI system built with:

- FastAPI (API layer)
- Ollama (local LLM inference)
- ChromaDB (vector store)
- LangChain (RAG pipeline)
- Docker (containerized)
- Prometheus metrics
- AWS EC2 deployment

## Features

✅ Upload documents  
✅ Semantic search + GenAI answers  
✅ Source-backed responses  
✅ Cloud ready  
✅ Observability metrics  

---

## Run Locally

```bash
docker build -t realtime-genai .
docker run -p 8000:8000 realtime-genai
Visit:

http://localhost:8000/docs

Tech Stack
FastAPI • Ollama • ChromaDB • LangChain • Docker • AWS

Architecture
Document Upload → Chunking → Embeddings → Vector DB → LLM Answering

Built as part of enterprise GenAI learning project.


---

# ✅ STEP 4 — Initialize Git

From inside `realtime_genai` folder:

```bash
git init
git add .
git commit -m "Initial enterprise GenAI RAG system"