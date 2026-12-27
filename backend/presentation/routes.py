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
for nomor in range(3, 31):
    if nomor % 2:
        service.tambah_kendaraan(f"Mobil Contoh {nomor}", "MOBIL", 300000, 2)
    else:
        service.tambah_kendaraan(f"Motor Contoh {nomor}", "MOTOR", 75000, 2)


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
