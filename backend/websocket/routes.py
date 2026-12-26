"""Endpoint WebSocket, halaman monitoring, dan server push."""

import asyncio
from pathlib import Path

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse

from backend.presentation.routes import service
from backend.websocket.manager import manager

router = APIRouter()
HALAMAN = Path(__file__).resolve().parents[1] / "templates" / "monitor.html"
JEDA_PUSH = 5  # detik


@router.get("/monitor")
def halaman_monitor():
    return FileResponse(HALAMAN)


@router.websocket("/ws/monitor")
async def ws_monitor(websocket: WebSocket):
    nama = await manager.connect(websocket)
    await manager.broadcast("info", f"{nama} terhubung.")
    try:
        while True:
            teks = await websocket.receive_text()
            await manager.broadcast("chat", f"{nama}: {teks[:200]}")
    except WebSocketDisconnect:
        pass
    finally:
        manager.disconnect(websocket)
        await manager.broadcast("info", f"{nama} terputus.")


async def server_push():
    """Pengganti setInterval: kirim ringkasan setiap 5 detik."""
    while True:
        await asyncio.sleep(JEDA_PUSH)
        data = service.laporan()
        await manager.broadcast(
            "push",
            f"Unit tersedia: {data['unit_tersedia']}, "
            f"sewa aktif: {data['sewa_aktif']}",
            ringkasan=data,
        )
