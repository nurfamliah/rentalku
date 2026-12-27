"""Presentation Layer (API): menerima request dan mengembalikan response."""

from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse

from backend.api.schemas import KendaraanRequest, SewaRequest
from backend.business_logic.exceptions import (
    DomainError,
    InvalidStockError,
    NotFoundError,
)
from backend.business_logic.service import RentalService
from backend.data_access.repository import MemoryRepository

router = APIRouter(prefix="/api")

service = RentalService(MemoryRepository(), MemoryRepository())
service.tambah_kendaraan("Toyota Avanza", "MOBIL", 350000, 3)
service.tambah_kendaraan("Honda Beat", "MOTOR", 80000, 1)
# Data contoh sampai 30 kendaraan, agar uji CSR dan SSR adil
MOBIL_LAIN = [
    ("Daihatsu Xenia", 325000),
    ("Toyota Innova Reborn", 500000),
    ("Honda Brio", 300000),
    ("Mitsubishi Xpander", 400000),
    ("Suzuki Ertiga", 350000),
    ("Toyota Calya", 300000),
    ("Daihatsu Sigra", 280000),
    ("Honda HR-V", 550000),
    ("Toyota Rush", 400000),
    ("Nissan Livina", 375000),
    ("Wuling Confero", 300000),
    ("Toyota Fortuner", 900000),
    ("Mitsubishi Pajero Sport", 950000),
    ("Toyota Agya", 275000),
]
MOTOR_LAIN = [
    ("Honda Vario 160", 120000),
    ("Yamaha NMAX", 150000),
    ("Honda Scoopy", 85000),
    ("Yamaha Mio M3", 70000),
    ("Honda PCX 160", 160000),
    ("Yamaha Aerox 155", 130000),
    ("Honda Genio", 80000),
    ("Yamaha Fazzio", 90000),
    ("Suzuki NEX II", 70000),
    ("Honda Supra X 125", 70000),
    ("Yamaha Fino", 75000),
    ("Honda CB150R", 130000),
    ("Yamaha Vixion", 125000),
    ("Suzuki Address", 80000),
]
for mobil, motor in zip(MOBIL_LAIN, MOTOR_LAIN):
    service.tambah_kendaraan(mobil[0], "MOBIL", mobil[1], 2)
    service.tambah_kendaraan(motor[0], "MOTOR", motor[1], 2)


def tangani_domain_error(request: Request, error: DomainError):
    if isinstance(error, NotFoundError):
        kode = 404
    elif isinstance(error, InvalidStockError):
        kode = 409
    else:
        kode = 400
    return JSONResponse(
        status_code=kode,
        content={"error": type(error).__name__, "pesan": str(error)},
    )


# ---------- Kendaraan ----------
@router.get("/kendaraan")
def daftar_kendaraan():
    return service.daftar_kendaraan()


@router.get("/kendaraan/{id_kendaraan}")
def detail_kendaraan(id_kendaraan: int):
    return service.detail_kendaraan(id_kendaraan)


@router.post("/kendaraan", status_code=status.HTTP_201_CREATED)
def tambah_kendaraan(data: KendaraanRequest):
    return service.tambah_kendaraan(
        data.nama, data.jenis, data.harga_per_hari, data.jumlah_unit)


@router.put("/kendaraan/{id_kendaraan}")
def ubah_kendaraan(id_kendaraan: int, data: KendaraanRequest):
    return service.ubah_kendaraan(
        id_kendaraan, data.nama, data.jenis,
        data.harga_per_hari, data.jumlah_unit)


@router.delete("/kendaraan/{id_kendaraan}")
def hapus_kendaraan(id_kendaraan: int):
    service.hapus_kendaraan(id_kendaraan)
    return {"pesan": "Kendaraan dihapus"}


# ---------- Penyewaan ----------
@router.post("/penyewaan", status_code=status.HTTP_201_CREATED)
def daftar_sewa_baru(data: SewaRequest):
    return service.sewa(data.id_kendaraan, data.nama, data.lama_hari, data.nik)


@router.get("/penyewaan")
def daftar_penyewaan():
    return service.daftar_sewa()


@router.post("/penyewaan/{id_sewa}/kembali")
def kembalikan(id_sewa: int):
    return service.kembalikan(id_sewa)


# ---------- Laporan ----------
@router.get("/laporan")
def laporan():
    return service.laporan()
