import warnings
import json
import asyncio
warnings.filterwarnings("ignore", category=DeprecationWarning)

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from backend.rag_engine import rag_engine

app = FastAPI(
    title="Farmer Scheme AI Chatbot API",
    description="RAG API with LangSmith Tracing & Streaming",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str
    language: str = "English"

@app.get("/")
def read_root():
    return {"status": "online", "message": "Agriculture RAG API is operational!"}

@app.post("/api/chat/stream")
async def chat_stream_endpoint(request: QueryRequest):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query string cannot be empty.")
    
    # Retrieve sources beforehand
    sources = rag_engine.get_sources(request.query)

    async def event_generator():
        # First send metadata (sources) as JSON line
        yield json.dumps({"type": "sources", "data": sources}) + "\n"
        
        # Stream response tokens
        async for token in rag_engine.stream_ask(request.query, request.language):
            yield json.dumps({"type": "token", "data": token}) + "\n"

    return StreamingResponse(event_generator(), media_type="application/x-ndjson")