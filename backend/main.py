import asyncio
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles

from backend.audit_log.tracker import LogEntry
from backend.business_logic.exceptions import DomainError
from backend.config import SECRET_TOKEN
from backend.presentation.audit_routes import router as audit_router
from backend.presentation.audit_routes import tracker
from backend.presentation.evaluasi_routes import router as evaluasi_router
from backend.presentation.routes import router, tangani_domain_error
from backend.presentation.web_routes import router as web_router
from backend.websocket.manager import manager
from backend.websocket.routes import router as ws_router
from backend.websocket.routes import server_push

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@asynccontextmanager
async def lifespan(app: FastAPI):
    tugas = asyncio.create_task(server_push())  # jalan saat server hidup
    yield
    tugas.cancel()


app = FastAPI(title="RentalKu - Sistem Manajemen Rental Kendaraan",
              lifespan=lifespan)
app.mount("/assets", StaticFiles(directory=FRONTEND), name="assets")
app.include_router(router)
app.include_router(audit_router)
app.include_router(evaluasi_router)
app.include_router(ws_router)
app.include_router(web_router)
app.add_exception_handler(DomainError, tangani_domain_error)


@app.middleware("http")
async def catat_aktivitas(request: Request, call_next):
    status_code = 500  # tetap 500 jika terjadi error yang tidak tertangani
    try:
        response = await call_next(request)
        status_code = response.status_code
        path = request.url.path
        if (request.method == "POST" and path.startswith("/api/penyewaan")
                and status_code < 300):
            aksi = ("Kendaraan dikembalikan." if path.endswith("/kembali")
                    else "Penyewaan baru dibuat.")
            await manager.broadcast("aktivitas", aksi)
        return response
    finally:
        ip = request.client.host if request.client else "tidak-diketahui"
        tracker.record_log(LogEntry(ip, request.url.path, status_code))


@app.get("/api/status")
def status_aplikasi():
    # Hanya menampilkan apakah token sudah terbaca, bukan nilainya
    return {"aplikasi": "RentalKu", "token_terkonfigurasi": bool(SECRET_TOKEN)}
