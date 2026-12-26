from fastapi import FastAPI

from backend.business_logic.exceptions import DomainError
from backend.config import SECRET_TOKEN
from backend.presentation.routes import router, tangani_domain_error

app = FastAPI(title="RentaalKu - Sistem Manajemen Rental Kendaraan")
app.include_router(router)
app.add_exception_handler(DomainError, tangani_domain_error)


@app.get("/")
def home():
    # Hanya menampilkan apakah token sudah terbaca, bukan nilainya
    return {"aplikasi": "RentalKu", "token_terkonfigurasi": bool(SECRET_TOKEN)}
