# Schemas stub
from pydantic import BaseModel
from typing import List, Optional

class UserSchema(BaseModel):
    id: int
    name: str

class SceneSpec(BaseModel):
    scene_id: str
    content: str

class LessonPlan(BaseModel):
    lesson_id: str
    title: str
    scenes: List[SceneSpec]

class QuestionIO(BaseModel):
    prompt: str
    answer: str

class GenerateReq(BaseModel):
    title: Optional[str] = None
    concept_id: Optional[int] = None
    question_type: Optional[str] = None
    # Add more fields as needed
