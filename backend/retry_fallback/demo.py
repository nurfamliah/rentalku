"""Pengujian retry dan fallback. Jalankan: python -m backend.retry_fallback.demo"""

from backend.ai_evaluator.interface import IAIEvaluator
from backend.ai_evaluator.mock_evaluator import MockAIEvaluator
from backend.retry_fallback.fallback import FallbackEvaluator
from backend.retry_fallback.retry import ResilientEvaluator


class FlakyEvaluator(IAIEvaluator):
    """Simulasi layanan yang gagal sebanyak jumlah_gagal kali."""

    def __init__(self, jumlah_gagal):
        self.sisa_gagal = jumlah_gagal

    def evaluate(self, data):
        if self.sisa_gagal > 0:
            self.sisa_gagal -= 1
            raise ConnectionError("Layanan AI tidak merespons")
        return MockAIEvaluator().evaluate(data)


data = {"nik": "1234567890123456", "lama_hari": 2, "riwayat_selesai": 0}
skenario = [
    ("1. Berhasil pada percobaan awal", 0),
    ("2. Gagal sementara lalu berhasil", 2),
    ("3. Gagal sampai batas retry, pakai fallback", 99),
]

for judul, jumlah_gagal in skenario:
    print(f"\n--- {judul} ---")
    evaluator = ResilientEvaluator(FlakyEvaluator(jumlah_gagal),
                                   FallbackEvaluator())
    print(evaluator.evaluate(data).model_dump())
