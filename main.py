from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from fastapi import FastAPI, UploadFile, File
from pdf_processor import extract_text_from_pdf_bytes
from chunker import chunk_pages
from topic_extractor import extract_topics_from_chunks
from topic_mapper import map_topics_to_chunks

app = FastAPI(title="AI Tutor – Phase 4")

app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    with open("frontend/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        return {"error": "Only PDF files are allowed"}

    pdf_bytes = await file.read()

    pages = extract_text_from_pdf_bytes(pdf_bytes)
    chunks = chunk_pages(pages)
    topics = extract_topics_from_chunks(chunks)
    topic_chunk_map = map_topics_to_chunks(topics, chunks)

    return {
        "pages_extracted": len(pages),
        "chunks_created": len(chunks),
        "chunks": chunks,
        "topics": topics,
        "topic_chunk_map": topic_chunk_map
    }

from summary_generator import generate_executive_summary

@app.post("/summary")
async def get_topic_summary(payload: dict):
    """
    payload = {
      "topic": "Conversational AI",
      "chunks": [...],
      "topic_chunk_map": {...}
    }
    """

    topic = payload["topic"]
    chunks = payload["chunks"]
    topic_chunk_map = payload["topic_chunk_map"]

    chunk_ids = topic_chunk_map.get(topic, [])

    if not chunk_ids:
        return {"error": "No content found for this topic"}

    summary = generate_executive_summary(topic, chunks, chunk_ids)

    return {
        "topic": topic,
        "summary": summary
    }

from chat_engine import answer_question


import json
@app.post("/chat")
async def chat_with_topic(payload: dict):
    topic = payload["topic"]
    question = payload["question"]
    chunks = payload["chunks"]
    topic_chunk_map = payload["topic_chunk_map"]

    chunk_ids = topic_chunk_map.get(topic, [])

    raw = answer_question(topic, question, chunks, chunk_ids)

    try:
        result = json.loads(raw)
    except:
        result = {
            "answer": raw,
            "source": "unknown"
        }

    return {
        "topic": topic,
        "question": question,
        "answer": result["answer"],
        "source": result["source"]
    }