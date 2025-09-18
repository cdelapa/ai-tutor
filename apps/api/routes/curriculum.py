from fastapi import APIRouter
from ..models import CurrNode

router = APIRouter()

@router.post("/curriculum/ingest", response_model=CurrNode)
def ingest_node(node: CurrNode):
    # stub: pretend to ingest
    return CurrNode(id=node.id or 1, label=node.label)

@router.get("/curriculum/nodes/{node_id}", response_model=CurrNode)
def get_node(node_id: int):
    # stub node
    return CurrNode(id=node_id, label="Stub Node")
