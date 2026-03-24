# FAQ Chatbot using FastAPI, LangChain & FAISS

## Overview
This project is an AI-powered FAQ chatbot that answers user queries using Retrieval-Augmented Generation (RAG).

## Features
- FastAPI backend
- LangChain integration
- FAISS vector database
- HuggingFace embeddings
- Streamlit UI
- Semantic search

## Tech Stack
- Python
- FastAPI
- LangChain
- FAISS
- HuggingFace
- Streamlit

## How to Run

### Install dependencies
pip install -r requirements.txt

### Create vector database
python -m app.vector_store

### Run FastAPI
uvicorn app.main:app --reload

### Run UI
streamlit run app/ui.py