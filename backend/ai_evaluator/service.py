"""Service evaluasi: hanya mengenal interface, bukan vendor tertentu."""

from backend.ai_evaluator.interface import IAIEvaluator
from backend.ai_evaluator.schemas import GradingSummary


class EvaluationService:
    def __init__(self, evaluator: IAIEvaluator):
        self.evaluator = evaluator

    def nilai(self, data: dict) -> GradingSummary:
        hasil = self.evaluator.evaluate(data)
        # Validasi ulang: evaluator pengganti bisa saja mengembalikan dict
        if isinstance(hasil, GradingSummary):
            hasil = hasil.model_dump()
        return GradingSummary.model_validate(hasil)
