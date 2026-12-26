"""Layanan cadangan: logika lokal jika evaluator utama gagal."""

from backend.ai_evaluator.interface import IAIEvaluator
from backend.ai_evaluator.schemas import GradingSummary


class FallbackEvaluator(IAIEvaluator):
    def evaluate(self, data: dict) -> GradingSummary:
        return GradingSummary(
            grade="C",
            similarity_score=0.5,
            notes="[FALLBACK] Perlu diperiksa manual oleh petugas",
        )
