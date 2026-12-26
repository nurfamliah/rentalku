"""Endpoint riwayat aktivitas."""

from fastapi import APIRouter

from backend.audit_log.tracker import MemoryLogTracker

router = APIRouter(prefix="/api")
tracker = MemoryLogTracker()


@router.get("/riwayat")
def riwayat():
    return tracker.get_summary()


@router.get("/uji-error")
def uji_error():
    # Sengaja gagal, hanya untuk menguji pencatatan status 500
    raise RuntimeError("Simulasi error server")
