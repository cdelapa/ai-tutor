from fastapi import APIRouter, HTTPException
from ..schemas import GenerateReq, LessonPlan, SceneSpec

router = APIRouter()

@router.post("/lessons/generate", response_model=LessonPlan)
def generate_lesson(req: GenerateReq):
    if not req.title:
        raise HTTPException(400, "title required")
    # stub lesson
    return LessonPlan(
        lesson_id="stub-lesson-id",
        title=req.title,
        scenes=[SceneSpec(scene_id="scene1", content="Stub scene content")]
    )

@router.get("/lessons/{lesson_id}", response_model=LessonPlan)
def get_lesson(lesson_id: str):
    # stub lesson
    return LessonPlan(
        lesson_id=lesson_id,
        title="Stub Lesson",
        scenes=[SceneSpec(scene_id="scene1", content="Stub scene content")]
    )
