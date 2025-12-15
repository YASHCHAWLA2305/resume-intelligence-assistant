Resume Intelligence Assistant (GenAI / RAG Project)
🔍 Overview

Resume Intelligence Assistant is a GenAI-powered application that enables natural-language querying over resume documents using a Retrieval-Augmented Generation (RAG) architecture.

The project demonstrates an end-to-end GenAI pipeline including document ingestion, text chunking, semantic embeddings, vector search, conversational memory, and a modular LLM interface.

This repository focuses on system design, data pipelines, and GenAI architecture, rather than a hosted SaaS deployment.

🎯 Key Features

📄 Resume ingestion (PDF / DOCX)

✂️ Text chunking for long documents

🔢 Vector embeddings for semantic search

🔍 Top-K retrieval using similarity search

🧠 Conversation memory for follow-up questions

🧩 LLM-agnostic design (plug-and-play model layer)

🖥️ Streamlit UI for interactive querying

🔐 Secure by design (no secrets committed)

🧠 Architecture (High Level)
Resume (PDF)
   ↓
Text Extraction
   ↓
Chunking
   ↓
Embeddings
   ↓
Vector Index
   ↓
Retriever
   ↓
Prompt Builder
   ↓
LLM (Pluggable)
   ↓
Answer

🛠️ Tech Stack
Core

Python

Streamlit (UI)

FAISS / Vector Indexing

Sentence Transformers (embeddings)

GenAI / NLP

Retrieval-Augmented Generation (RAG)

Prompt engineering

Conversational memory

Optional / Pluggable

OpenAI

Hugging Face

Local LLMs (Ollama, etc.)

🔌 LLM Integration (Intentional Design Choice)

For security, cost control, and simplicity, external LLM APIs are disabled in this public repository.

The project is intentionally designed to be LLM-agnostic.