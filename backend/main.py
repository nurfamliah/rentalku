from fastapi import FastAPI, Request

from backend.audit_log.tracker import LogEntry
from backend.business_logic.exceptions import DomainError
from backend.config import SECRET_TOKEN
from backend.presentation.audit_routes import router as audit_router
from backend.presentation.audit_routes import tracker
from backend.presentation.evaluasi_routes import router as evaluasi_router
from backend.presentation.routes import router, tangani_domain_error

app = FastAPI(title="RentalKu - Sistem Manajemen Rental Kendaraan")
app.include_router(router)
app.include_router(audit_router)
app.include_router(evaluasi_router)
app.add_exception_handler(DomainError, tangani_domain_error)


@app.middleware("http")
async def catat_aktivitas(request: Request, call_next):
    status_code = 500  # tetap 500 jika terjadi error yang tidak tertangani
    try:
        response = await call_next(request)
        status_code = response.status_code
        return response
    finally:
        ip = request.client.host if request.client else "tidak-diketahui"
        tracker.record_log(LogEntry(ip, request.url.path, status_code))


@app.get("/")
def home():
    # Hanya menampilkan apakah token sudah terbaca, bukan nilainya
    return {"aplikasi": "RentalKu", "token_terkonfigurasi": bool(SECRET_TOKEN)}
