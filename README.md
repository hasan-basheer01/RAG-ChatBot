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
