from sqlmodel import SQLModel, Field
from typing import Optional

class Concept(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str] = None

class Lesson(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    content_hash: Optional[str] = None

class Question(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    prompt: str
    answer: str

class CurrNode(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    label: str

class CurrEdge(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    source_id: int
    target_id: int

class Attempt(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    question_id: int
    user_id: int
    response: str
    correct: bool
