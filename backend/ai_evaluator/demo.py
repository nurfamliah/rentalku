"""Pengujian AI Evaluator. Jalankan: python -m backend.ai_evaluator.demo"""

from pydantic import ValidationError

from backend.ai_evaluator.interface import IAIEvaluator
from backend.ai_evaluator.mock_evaluator import MockAIEvaluator
from backend.ai_evaluator.service import EvaluationService


class EvaluatorKetat(IAIEvaluator):
    """Implementasi pengganti."""

    def evaluate(self, data):
        return {"grade": "C", "similarity_score": 0.55,
                "notes": "Penilaian ketat"}


class EvaluatorRusak(IAIEvaluator):
    """Sengaja mengembalikan skor di luar rentang."""

    def evaluate(self, data):
        return {"grade": "A", "similarity_score": 1.5, "notes": "Salah"}


data = {"nik": "1234567890123456", "lama_hari": 2, "riwayat_selesai": 0}

for evaluator in (MockAIEvaluator(), EvaluatorKetat(), EvaluatorRusak()):
    print(f"--- {type(evaluator).__name__} ---")
    try:
        print(EvaluationService(evaluator).nilai(data).model_dump())
    except ValidationError as error:
        print("Ditolak Pydantic:", error.errors()[0]["msg"])
