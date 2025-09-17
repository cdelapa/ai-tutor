from __future__ import annotations
from fastapi import FastAPI, HTTPException

app = FastAPI(title="AI Tutor API", version="0.0.1")

@app.get("/health")
def health():
    return {"ok": True}

# stubs you will expand with Copilot
@app.post("/lessons/generate")
def generate_lesson(payload: dict):
    title = payload.get("title")
    if not title:
        raise HTTPException(400, "title required")
    # pretend to enqueue a render job; return stub lesson id/hash
    return {"lesson_id": "stub-lesson-id", "status": "PENDING", "content_hash": "stubhash"}
