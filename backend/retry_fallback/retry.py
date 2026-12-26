"""Retry dengan exponential backoff, lalu fallback."""

import time

from backend.ai_evaluator.interface import IAIEvaluator
from backend.ai_evaluator.schemas import GradingSummary
from backend.retry_fallback.logger import tulis_log

MAKS_RETRY = 3  # di luar percobaan awal


class ResilientEvaluator(IAIEvaluator):
    def __init__(self, utama: IAIEvaluator, cadangan: IAIEvaluator,
                 jeda_awal=1, sleep=time.sleep):
        self.utama = utama
        self.cadangan = cadangan
        self.jeda_awal = jeda_awal
        self.sleep = sleep

    def evaluate(self, data: dict) -> GradingSummary:
        nama = type(self.utama).__name__
        total = MAKS_RETRY + 1

        for percobaan in range(1, total + 1):
            try:
                hasil = self.utama.evaluate(data)
                tulis_log(nama, percobaan, "success", False)
                return hasil
            except Exception:
                tulis_log(nama, percobaan, "failed", False)
                if percobaan < total:
                    jeda = self.jeda_awal * 2 ** (percobaan - 1)  # 1, 2, 4
                    print(f"Percobaan {percobaan} gagal, ulang dalam {jeda} detik")
                    self.sleep(jeda)

        print("Semua percobaan gagal, memakai layanan cadangan")
        hasil = self.cadangan.evaluate(data)
        tulis_log(type(self.cadangan).__name__, total + 1, "success", True)
        return hasil
