"""Skema hasil evaluasi. Semua hasil wajib lolos validasi ini."""

from typing import Literal

from pydantic import BaseModel, Field


class GradingSummary(BaseModel):
    grade: Literal["A", "B", "C", "D"]
    similarity_score: float = Field(ge=0.0, le=1.0)  # skor kelayakan
    notes: str
