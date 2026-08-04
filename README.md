# 🌾 AgriAssist AI — Tamil Nadu Agricultural Scheme & Welfare Advisor

**AgriAssist AI** is an enterprise-grade, retrieval-augmented generation (RAG) conversational platform engineered to assist farmers, agricultural officers, and rural entrepreneurs across Tamil Nadu. The system translates complex government policy documents, government orders (GOs), seed subsidy tables, and welfare procedures into actionable advice delivered in **English**, **Tamil (தமிழ்)**, and **Tanglish (Colloquial Roman Tamil)**.

Built on top of a decoupled architecture using **Streamlit** for the dynamic user interface, **FastAPI** for high-throughput streaming backend microservices, **LangChain** for RAG chain orchestration, and **OpenAI (`gpt-4o-mini`)** for intelligent natural language processing.

---

## 📸 System Architecture & Pipeline Workflow

The platform operates through a decoupled Client-Server architecture where user requests are processed asynchronously via Server-Sent Events (SSE) and chunked JSON streams.

```text
┌─────────────────────────────────────────────────────────────────────────────────┐
│                                FRONTEND (Streamlit)                             │
│                                                                                 │
│  ┌──────────────────────┐   ┌──────────────────────┐   ┌─────────────────────┐  │
│  │ Custom CSS Engine    │   │  Dynamic Theme State │   │ Multi-lingual Dict  │  │
│  │ (Fixed Overlays/SVG) │   │  (Dark / Light Mode) │   │ (EN / TA / Tanglish)│  │
│  └──────────┬───────────┘   └──────────┬───────────┘   └──────────┬──────────┘  │
└─────────────┼──────────────────────────┼──────────────────────────┼─────────────┘
              │                          │                          │
              └──────────────────────────┼──────────────────────────┘
                                         │
                                HTTP POST Stream Request
                                (/api/chat/stream)
                                         │
┌────────────────────────────────────────┼────────────────────────────────────────┐
│                                        ▼                                        │
│                               BACKEND (FastAPI API)                             │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                            Query Parsing & Intent                         │  │
│  └─────────────────────────────────────┬─────────────────────────────────────┘  │
│                                        │                                        │
│                                        ▼                                        │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                         Vector DB Retrieval Chain                         │  │
│  │                       (Similarity Search / Top-K)                         │  │
│  └─────────────────────────────────────┬─────────────────────────────────────┘  │
│                                        │ Context Documents + Prompt Template    │
│                                        ▼                                        │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                          LLM Orchestration Engine                         │  │
│  │                       (LangChain + OpenAI GPT-4o-mini)                    │  │
│  └─────────────────────────────────────┬─────────────────────────────────────┘  │
│                                        │ Token Chunks + Source Metadata         │
└────────────────────────────────────────┼────────────────────────────────────────┘
                                         │
                                         ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         OBSERVABILITY & MONITORING                              │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                           LangSmith Tracing                               │  │
│  │                (Latency, Token Usage, Chain Evaluation)                   │  │
│  └───────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘

A Tamil Nadu Agriculture Scheme Assistant built with Streamlit for the frontend and FastAPI for the backend. This app uses RAG (Retrieval-Augmented Generation) with FAISS vector search and OpenAI embeddings to answer farmer questions from verified document sources.

## Features

- Streamlit chat interface for Q&A
- FastAPI streaming backend (`/api/chat/stream`)
- FAISS vectorstore for document retrieval
- OpenAI embeddings and chat model
- Dark/light theming and custom sidebar UI
- Tamil and English support

## Requirements

- Python 3.11+ recommended
- `pip` package manager
- OpenAI API credentials

## Install

```bash
cd d:\RAG-ChatBot
python -m venv venv
venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root with your OpenAI API key and any other environment variables required by the OpenAI client:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Prepare the Vectorstore

The backend expects a FAISS vectorstore in `vectorstore/`. Generate it from the PDF source before starting the API:

```bash
python backend\pdf_processor.py
```

This script loads `data/Agriculture.pdf`, splits it into chunks, creates OpenAI embeddings, and saves the FAISS index to `vectorstore/`.

## Run the Backend API

Start the FastAPI backend before opening the Streamlit app:

```bash
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

The Streamlit app expects the backend at `http://127.0.0.1:8000/api/chat/stream`.

## Run the Streamlit App

In a separate terminal, run:

```bash
streamlit run app.py
```

Open the local Streamlit URL shown in the terminal (usually `http://localhost:8501`).

## Project Structure

```
app.py
requirements.txt
styles.css
backend/
  main.py
  pdf_processor.py
  rag_engine.py
data/
streamlit/
config.toml
vectorstore/
  index.faiss
```

- `app.py`: Streamlit frontend and theme injection
- `styles.css`: custom UI styling and dark/light mode overrides
- `backend/main.py`: FastAPI server exposing the chat stream endpoint
- `backend/pdf_processor.py`: loads PDF and builds FAISS vectorstore
- `backend/rag_engine.py`: vector retrieval and OpenAI streaming logic
- `data/`: source PDF document(s)
- `vectorstore/`: saved FAISS index

## Notes

- Make sure `data/Agriculture.pdf` exists before running `pdf_processor.py`.
- If you make changes to the document or want to refresh search results, regenerate the vectorstore.
- The backend relies on OpenAI models and embeddings. Check your usage limits if you see rate or quota errors.

## Troubleshooting

- If the app cannot connect to the API, verify `uvicorn` is running and the endpoint is reachable.
- If the PDF processor fails, confirm that `data/Agriculture.pdf` exists and `OPENAI_API_KEY` is set.
- If the Streamlit UI appears dark/low-contrast in dark mode, update `styles.css` and restart the app.



