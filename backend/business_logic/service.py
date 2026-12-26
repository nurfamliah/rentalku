"""Business Logic Layer: aturan bisnis rental kendaraan."""

from uuid import uuid4

from backend.business_logic.exceptions import (
    InvalidNameError,
    InvalidStockError,
    InvalidValueError,
    NotFoundError,
)

JENIS_VALID = ("MOBIL", "MOTOR")


class RentalService:
    def __init__(self, kendaraan_repo, sewa_repo):
        self.kendaraan_repo = kendaraan_repo
        self.sewa_repo = sewa_repo

    # ---------- Validasi ----------
    def _validasi_kendaraan(self, nama, jenis, harga, unit):
        if len(nama.strip()) < 3:
            raise InvalidNameError("Nama kendaraan minimal 3 karakter")
        if jenis.upper() not in JENIS_VALID:
            raise InvalidValueError("Jenis harus MOBIL atau MOTOR")
        if harga <= 0:
            raise InvalidValueError("Harga per hari harus lebih dari 0")
        if unit < 0:
            raise InvalidStockError("Jumlah unit tidak boleh minus")

    # ---------- CRUD Kendaraan ----------
    def tambah_kendaraan(self, nama, jenis, harga, unit):
        self._validasi_kendaraan(nama, jenis, harga, unit)
        return self.kendaraan_repo.add({
            "nama": nama.strip(),
            "jenis": jenis.upper(),
            "harga_per_hari": harga,
            "jumlah_unit": unit,
        })

    def daftar_kendaraan(self):
        return self.kendaraan_repo.get_all()

    def detail_kendaraan(self, id_kendaraan):
        kendaraan = self.kendaraan_repo.get(id_kendaraan)
        if kendaraan is None:
            raise NotFoundError("Kendaraan tidak ditemukan")
        return kendaraan

    def ubah_kendaraan(self, id_kendaraan, nama, jenis, harga, unit):
        kendaraan = self.detail_kendaraan(id_kendaraan)
        self._validasi_kendaraan(nama, jenis, harga, unit)
        kendaraan.update(nama=nama.strip(), jenis=jenis.upper(),
                         harga_per_hari=harga, jumlah_unit=unit)
        return kendaraan

    def hapus_kendaraan(self, id_kendaraan):
        self.detail_kendaraan(id_kendaraan)
        for sewa in self.sewa_repo.get_all():
            if sewa["id_kendaraan"] == id_kendaraan and sewa["status"] == "AKTIF":
                raise InvalidValueError("Kendaraan masih disewa, tidak bisa dihapus")
        self.kendaraan_repo.delete(id_kendaraan)

    # ---------- Stok ----------
    def kurangi_unit(self, id_kendaraan, jumlah):
        kendaraan = self.detail_kendaraan(id_kendaraan)
        if jumlah <= 0:
            raise InvalidValueError("Jumlah pengurangan harus lebih dari 0")
        if kendaraan["jumlah_unit"] - jumlah < 0:
            raise InvalidStockError(
                f"Unit tidak cukup, tersedia {kendaraan['jumlah_unit']}")
        kendaraan["jumlah_unit"] -= jumlah
        return kendaraan

    # ---------- Penyewaan ----------
    def sewa(self, id_kendaraan, penyewa, lama_hari, nik=None):
        kendaraan = self.detail_kendaraan(id_kendaraan)
        if len(penyewa.strip()) < 3:
            raise InvalidNameError("Nama penyewa minimal 3 karakter")
        if not 1 <= lama_hari <= 30:
            raise InvalidValueError("Lama sewa harus 1 sampai 30 hari")
        self.kurangi_unit(id_kendaraan, 1)
        return self.sewa_repo.add({
            "token": str(uuid4()),
            "nik": nik,
            "id_kendaraan": id_kendaraan,
            "penyewa": penyewa.strip(),
            "lama_hari": lama_hari,
            "total_biaya": kendaraan["harga_per_hari"] * lama_hari,
            "status": "AKTIF",
        })

    def detail_sewa(self, id_sewa):
        sewa = self.sewa_repo.get(id_sewa)
        if sewa is None:
            raise NotFoundError("Data penyewaan tidak ditemukan")
        return sewa

    def kembalikan(self, id_sewa):
        sewa = self.detail_sewa(id_sewa)
        if sewa["status"] != "AKTIF":
            raise InvalidValueError("Kendaraan sudah dikembalikan")
        self.detail_kendaraan(sewa["id_kendaraan"])["jumlah_unit"] += 1
        sewa["status"] = "SELESAI"
        return sewa

    def daftar_sewa(self):
        return self.sewa_repo.get_all()

    # ---------- Laporan ----------
    def laporan(self):
        kendaraan = self.kendaraan_repo.get_all()
        sewa = self.sewa_repo.get_all()
        return {
            "total_kendaraan": len(kendaraan),
            "unit_tersedia": sum(k["jumlah_unit"] for k in kendaraan),
            "sewa_aktif": sum(1 for s in sewa if s["status"] == "AKTIF"),
            "total_pendapatan": sum(s["total_biaya"] for s in sewa),
        }
