from fastapi import APIRouter
from ..schemas import GenerateReq, QuestionIO

router = APIRouter()

@router.post("/questions/generate", response_model=QuestionIO)
def generate_question(req: GenerateReq):
    # stub question
    return QuestionIO(prompt="Stub question?", answer="Stub answer")
