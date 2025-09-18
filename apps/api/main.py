from __future__ import annotations
from fastapi import FastAPI
from .routes import health, concepts, lessons, questions, curriculum

app = FastAPI(title="AI Tutor API", version="0.0.1")
app.include_router(health.router)
app.include_router(concepts.router)
app.include_router(lessons.router)
app.include_router(questions.router)
app.include_router(curriculum.router)
