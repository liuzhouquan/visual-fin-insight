"""
Pydantic schemas (placeholder).
"""
from typing import List
from pydantic import BaseModel, Field

class QueryAnalysis(BaseModel):
    is_clear: bool = Field(description="Is the query clear and answerable?")
    questions: List[str] = Field(default_factory=list, description="Rewritten queries")
    clarification_needed: str = Field(default="", description="If unclear, what to ask")

class QueryTypeClassification(BaseModel):
    requires_text: bool = Field(description="Does this need text RAG?")
    requires_visual: bool = Field(description="Does this need visual RAG?")
    reasoning: str = Field(description="Reasoning for the decision")
