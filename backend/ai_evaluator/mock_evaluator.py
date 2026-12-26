"""Evaluator tiruan (simulasi AI) berbasis aturan sederhana."""

from backend.ai_evaluator.interface import IAIEvaluator
from backend.ai_evaluator.schemas import GradingSummary


class MockAIEvaluator(IAIEvaluator):
    def evaluate(self, data: dict) -> GradingSummary:
        skor = 0.0
        catatan = []

        nik = data.get("nik") or ""
        if len(nik) == 16 and nik.isdigit():
            skor += 0.4
            catatan.append("NIK lengkap")
        else:
            catatan.append("NIK tidak ada atau tidak valid")

        if data.get("lama_hari", 0) <= 7:
            skor += 0.3
            catatan.append("lama sewa wajar")
        else:
            skor += 0.1
            catatan.append("lama sewa lebih dari 7 hari")

        if data.get("riwayat_selesai", 0) > 0:
            skor += 0.3
            catatan.append("pernah mengembalikan kendaraan")
        else:
            skor += 0.15
            catatan.append("belum ada riwayat sewa")

        skor = round(skor, 2)
        if skor >= 0.85:
            grade = "A"
        elif skor >= 0.7:
            grade = "B"
        elif skor >= 0.5:
            grade = "C"
        else:
            grade = "D"

        return GradingSummary(grade=grade, similarity_score=skor,
                              notes=", ".join(catatan))
