from __future__ import annotations
from typing import List, Optional
from pydantic import BaseModel, Field

class Step(BaseModel):
    number: int = Field(..., ge=1, description="1-based step index")
    action: str
    expected: str
    data: Optional[str] = None  # test data for this step (if any)

class TestCase(BaseModel):
    id: str  # e.g., TC-LOGIN-001
    title: str
    requirement_id: Optional[str] = None  # e.g., US-01
    type: str = Field(..., description="positive | negative | boundary")
    priority: str = Field(..., description="P0 | P1 | P2")
    preconditions: Optional[str] = None
    postconditions: Optional[str] = None
    tags: List[str] = []
    steps: List[Step]

class TestCaseBatch(BaseModel):
    feature: str
    notes: Optional[str] = None
    cases: List[TestCase]
