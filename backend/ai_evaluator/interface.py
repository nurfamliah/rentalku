"""Kontrak yang harus dipenuhi semua evaluator."""

from abc import ABC, abstractmethod

from backend.ai_evaluator.schemas import GradingSummary


class IAIEvaluator(ABC):
    @abstractmethod
    def evaluate(self, data: dict) -> GradingSummary:
        pass
