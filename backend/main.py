from fastapi import FastAPI

from backend.config import SECRET_TOKEN

app = FastAPI(title="RentalKu - Sistem Manajemen Rental Kendaraan")


@app.get("/")
def home():
    # Hanya menampilkan apakah token sudah terbaca, bukan nilainya
    return {"aplikasi": "RentalKu", "token_terkonfigurasi": bool(SECRET_TOKEN)}
