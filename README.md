
# Enterprise RAG Chatbot

## Project Title

Production-Ready Enterprise Document Intelligence Platform

## Overview

Enterprise RAG Chatbot is an AI-powered document question-answering
application that allows users to upload enterprise documents
and ask questions using natural language.

The application retrieves relevant information from uploaded
documents and generates context-grounded answers using an LLM.

## Key Features

- Multiple PDF document uploads
- Document text extraction
- Intelligent document chunking
- Embedding generation
- ChromaDB vector storage
- Hybrid retrieval using BM25 and vector search
- Reciprocal Rank Fusion
- Cross-encoder reranking
- LLM-powered answer generation
- Conversational memory
- Source citations
- Real-time response streaming
- RAG evaluation

## Technology Stack

- Python
- LangChain
- OpenAI
- ChromaDB
- BM25
- FastAPI
- Streamlit
- RAGAS
- LangSmith
- Pytest
- Docker

## Local Development Setup

### Prerequisites
- Python 3.11
- Git
- VS Code

### Create Virtual Environment

```bash
python -m venv .venv
```

## Running the Backend

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

## Project Status

Currently in Phase 1: Project Setup.

## Configuration Management

Application settings are managed centrally using Pydantic Settings.

Configuration is loaded from environment variables and the local `.env` file.

### Configuration files

- `.env`: Local application configuration and secrets.
- `.env.example`: Configuration template.
- `app/core/config.py`: Central settings implementation.

### Configuration categories

- Application settings
- OpenAI model configuration
- ChromaDB configuration
- Document processing configuration
- LangSmith tracing configuration

Sensitive values such as API keys are excluded from version control.

### Local setup

1. Create a `.env` file using `.env.example` as a template.
2. Configure the required API credentials.
3. Install the project dependencies.
4. Run the application from the project root.