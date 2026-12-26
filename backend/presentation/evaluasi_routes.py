"""Endpoint detail penyewaan beserta hasil evaluasi."""

from fastapi import APIRouter

from backend.ai_evaluator.mock_evaluator import MockAIEvaluator
from backend.ai_evaluator.service import EvaluationService
from backend.presentation.routes import service
from backend.retry_fallback.fallback import FallbackEvaluator
from backend.retry_fallback.retry import ResilientEvaluator

router = APIRouter(prefix="/api")
evaluation_service = EvaluationService(
    ResilientEvaluator(MockAIEvaluator(), FallbackEvaluator())
)


@router.get("/penyewaan/{id_sewa}")
def detail_penyewaan(id_sewa: int):
    sewa = service.detail_sewa(id_sewa)
    riwayat = sum(
        1 for s in service.daftar_sewa()
        if s["nik"] and s["nik"] == sewa["nik"] and s["status"] == "SELESAI"
        and s["id"] != sewa["id"]
    )
    hasil = evaluation_service.nilai({**sewa, "riwayat_selesai": riwayat})
    return {**sewa, "evaluasi": hasil}
