from fastapi import APIRouter
from ..models import Concept

router = APIRouter()

@router.post("/concepts")
def upsert_concept(concept: Concept):
    # stub: pretend to upsert
    return {"id": concept.id or 1, "name": concept.name, "description": concept.description}
