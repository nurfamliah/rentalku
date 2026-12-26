"""Model request Pydantic untuk validasi data dari API."""

from typing import Literal

from pydantic import BaseModel, Field


class KendaraanRequest(BaseModel):
    # Panjang nama sengaja divalidasi di Business Logic Layer
    nama: str
    jenis: Literal["MOBIL", "MOTOR"]
    harga_per_hari: int = Field(gt=0)
    jumlah_unit: int = Field(ge=0)


class SewaRequest(BaseModel):
    id_kendaraan: int = Field(gt=0)
    nama: str = Field(min_length=3, max_length=60)
    nik: str = Field(pattern=r"^[0-9]{16}$")
    lama_hari: int = Field(ge=1, le=30)
