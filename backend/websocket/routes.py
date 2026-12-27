"""Endpoint WebSocket, halaman monitoring, dan server push."""

import asyncio

from fastapi import APIRouter, Request, WebSocket, WebSocketDisconnect

from backend.presentation.routes import service
from backend.presentation.web_routes import templates
from backend.websocket.manager import manager

router = APIRouter()
JEDA_PUSH = 5  # detik


@router.get("/monitor")
def halaman_monitor(request: Request):
    return templates.TemplateResponse(request, "monitor.html")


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
